# more_tools.py — Wikipedia, Arxiv, file, and CSV tools

from langchain_core.tools import tool
from pathlib import Path
import wikipedia
import arxiv
import pandas as pd


@tool
def wikipedia_lookup(topic: str) -> str:
    """Get a short encyclopedia summary of a topic, like people, places, or concepts."""
    try:
        return wikipedia.summary(topic, sentences=3)
    except Exception as e:
        return f"Error: {e}"


@tool
def arxiv_search(query: str) -> str:
    """Search arxiv.org for recent academic papers on a topic."""
    try:
        client = arxiv.Client()

        search = arxiv.Search(
            query=query,
            max_results=3,
            sort_by=arxiv.SortCriterion.SubmittedDate
        )

        out = []

        for paper in client.results(search):
            out.append(
                f"{paper.title} ({paper.published.year}): "
                f"{paper.summary[:200]}..."
            )

        return "\n\n".join(out) if out else "No papers found."

    except Exception as e:
        return f"Error: {e}"


@tool
def read_text_file(path: str) -> str:
    """Read and return the contents of a plain-text file at the given path."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()[:3000]
    except Exception as e:
        return f"Error: {e}"


@tool
def read_csv_summary(path: str) -> str:
    """Read a CSV file and return its shape, column names, and first rows."""
    try:
        df = pd.read_csv(path)

        return (
            f"Rows: {len(df)}, Columns: {list(df.columns)}\n"
            f"Preview:\n{df.head().to_string()}"
        )

    except Exception as e:
        return f"Error: {e}"


if __name__ == "__main__":
    Path("sample.txt").write_text(
        "This is a test text file.\n"
        "It has multiple lines.\n"
        "LangChain tools can read it.",
        encoding="utf-8"
    )

    df = pd.DataFrame({
        "student": ["Ali", "Sara", "Omar"],
        "score": [95, 88, 76],
        "course": ["CMPS 3120", "CMPS 3620", "CMPS 3120"]
    })

    df.to_csv("students.csv", index=False)

    print("\n--- Wikipedia Test ---")
    print(wikipedia_lookup.invoke({"topic": "Python programming language"}))

    print("\n--- Arxiv Test ---")
    print(arxiv_search.invoke({"query": "large language models education"}))

    print("\n--- Text File Test ---")
    print(read_text_file.invoke({"path": "sample.txt"}))

    print("\n--- CSV File Test ---")
    print(read_csv_summary.invoke({"path": "students.csv"}))