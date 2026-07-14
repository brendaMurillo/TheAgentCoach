from langchain_ollama import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
llm = ChatOllama(model="llama3.2")
messages = [
    SystemMessage(content="Store all mentioned user info (name, age, profession, city and email) and if it isint stated, put as null. Try to have all variablues filled if they mention it. after storing, return output"),
    HumanMessage(content="So this is Marcus Chen, he's around 29 i think, does software engineering over at a startup in Berlin, no idea about his email"),
]
response = llm.invoke(messages)
print(response.content)