from sentence_transformers import SentenceTransformer, util

m = SentenceTransformer("all-MiniLM-L6-v2")

v = m.encode([
    "I love this movie",
    "This film is great",
    "The weather is cold",
])

print(util.cos_sim(v[0], v[1]))
print(util.cos_sim(v[0], v[2]))