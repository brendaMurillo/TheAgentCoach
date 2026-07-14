# temperature_demo.py - see how temperature changes creativity
from langchain_ollama import ChatOllama

prompt = "Write a 6-word slogan for a coffee shop."

for temp in [0.0, 0.9]:
    llm = ChatOllama(model="llama3.2", temperature=temp)

    print(f"\n--- temperature = {temp} ---")

    for run in range(2):
        print(llm.invoke(prompt).content)