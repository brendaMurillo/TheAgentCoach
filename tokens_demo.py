import tiktoken
enc = tiktoken.get_encoding("cl100k_base")
text = "Agnetic AI is unstoppable?"
ids = enc.encode(text)
print(len(ids))
print([enc.decode([i]) for i in ids])