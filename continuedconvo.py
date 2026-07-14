from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage

llm = ChatOllama(model="llama3.2")

# First turn: tell it our name
turn1 = llm.invoke([
    HumanMessage(content="My name is Sam. Remember it.")
])

print("AI:", turn1.content)

# Second turn WITHOUT history - the model has no idea who we are
forgetful = llm.invoke([
    HumanMessage(content="What is my name?")
])

print("No history -> AI:", forgetful.content)

# Third turn WITH history - now we include the previous conversation
remembered = llm.invoke([
    HumanMessage(content="My name is Brendi. Remember it."),
    AIMessage(content=turn1.content),
    HumanMessage(content="What is my name?")
])

print("With history -> AI:", remembered.content)