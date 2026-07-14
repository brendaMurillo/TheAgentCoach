"""
ingest.py — Build the RAG knowledge base for the Agent Coach (Project 2, Milestone 2).

Loads course materials (PDF or .docx — syllabus, lecture notes, etc.), splits
them into chunks, embeds the chunks with a local Ollama embedding model, and
stores them in a Chroma vector store on disk. coach_v2.py's `course_search`
tool reads from the store this script builds — run this first, and rerun it
any time you add or change a course file.

Usage:
    ollama pull nomic-embed-text                     # once, if you haven't already
    python ingest.py                                 # ingest everything in ./course_pdfs
    python ingest.py syllabus.pdf notes.docx          # or ingest specific files instead
"""

import glob
import os
import sys

from langchain_chroma import Chroma
from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Keep these in sync with the same constants in coach_v2.py — course_search
# reads from exactly this collection/directory.
PDF_FOLDER = "course_pdfs"  # accepts .pdf AND .docx despite the name
CHROMA_DIR = "./chroma_course_db"
COLLECTION_NAME = "course_materials"
EMBED_MODEL = "nomic-embed-text"
SUPPORTED_EXTENSIONS = (".pdf", ".docx")

# Quiz Q10 / Milestone 2 guidance: "around 600-800 [characters], with some
# overlap, to balance focus and context."
CHUNK_SIZE = 700
CHUNK_OVERLAP = 100


def get_input_paths():
    """Command-line paths if given, otherwise every PDF/docx in PDF_FOLDER."""
    if len(sys.argv) > 1:
        return sys.argv[1:]

    if not os.path.isdir(PDF_FOLDER):
        os.makedirs(PDF_FOLDER, exist_ok=True)
        print(f"Created '{PDF_FOLDER}/' — drop your syllabus/lecture-note PDFs or Word docs in there and rerun.")
        return []

    paths = []
    for ext in SUPPORTED_EXTENSIONS:
        paths.extend(glob.glob(os.path.join(PDF_FOLDER, f"*{ext}")))
    return sorted(paths)


def load_document(path):
    """Dispatch to the right loader based on file extension."""
    ext = os.path.splitext(path)[1].lower()
    if ext == ".pdf":
        return PyPDFLoader(path).load()
    if ext == ".docx":
        return Docx2txtLoader(path).load()
    raise ValueError(f"Unsupported file type: {ext} (only .pdf and .docx are supported)")


def load_and_split(pdf_paths):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

    all_chunks = []
    for path in pdf_paths:
        if not os.path.exists(path):
            print(f"  Skipping {path} (not found).")
            continue

        print(f"Loading {path} ...")
        try:
            pages = load_document(path)
        except Exception as e:
            print(f"  Skipping {path} ({e}).")
            continue

        # Tag every chunk with a clean source filename so course_search can
        # cite where an answer came from.
        for page in pages:
            page.metadata["source"] = os.path.basename(path)

        chunks = splitter.split_documents(pages)
        print(f"  -> {len(pages)} page(s) -> {len(chunks)} chunk(s)")
        all_chunks.extend(chunks)

    return all_chunks


def ingest(pdf_paths):
    if not pdf_paths:
        print("Nothing to ingest. Add a .pdf or .docx file to 'course_pdfs/' and run again.")
        return

    chunks = load_and_split(pdf_paths)
    if not chunks:
        print("Nothing was ingested.")
        return

    print(f"\nEmbedding {len(chunks)} chunk(s) with '{EMBED_MODEL}' (make sure `ollama serve` is running)...")
    embeddings = OllamaEmbeddings(model=EMBED_MODEL)

    # Chroma auto-persists to disk as documents are added — no manual
    # .persist() call needed with langchain_chroma.
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_DIR,
    )
    vector_store.add_documents(chunks)

    print(f"Done. {len(chunks)} chunk(s) stored in '{CHROMA_DIR}' (collection '{COLLECTION_NAME}').")
    print("You can now run coach_v2.py and ask a question that's only answered in your PDFs.")


if __name__ == "__main__":
    ingest(get_input_paths())