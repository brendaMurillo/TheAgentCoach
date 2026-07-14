# compare_models.py - same prompts across several local models

from langchain_ollama import ChatOllama

models = ["llama3.2", "mistral", "qwen2.5:0.5b"]
# Edit this list to match the models you have pulled in Ollama.

prompts = [
    "What is the capital of Australia?",  # factual
    "Write a two-line poem about coffee.",  # creative
    "If a shirt costs $20 after a 50% discount, what was the original price?",  # reasoning
]

for prompt in prompts:
    # Outer loop: each question
    print("\n" + "=" * 60)
    print("PROMPT:", prompt)

    for name in models:
        # Inner loop: each model
        try:
            llm = ChatOllama(model=name, temperature=0)
            answer = llm.invoke(prompt).content
            print(f"\n[{name}] -> {answer.strip()}")

        except Exception as e:
            # A model might not be installed
            print(f"\n[{name}] skipped: {e}")