# tool_search.py
# Free, keyless search tool for an agent

from langchain_core.tools import tool
from ddgs import DDGS


@tool
def web_search(query: str) -> str:
    """
    Search the web for current information on a topic.
    Use this for recent events, facts, or anything you are unsure about.
    """
    # Open a search session
    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=3))

    # If no results came back
    if not results:
        return "No results found."

    # Combine the title and snippet of each result into readable text
    return "\n\n".join(
        f"{r['title']}: {r['body']}"
        for r in results
    )


# For testing
if __name__ == "__main__":
    user_query = input("What do you want to search? ")

    result = web_search.invoke({"query": user_query})

    print("\nSearch Results:\n")
    print(result)