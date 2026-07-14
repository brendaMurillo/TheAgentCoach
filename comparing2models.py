# tool_calculator.py
# A safe calculator tool for an agent

from langchain_core.tools import tool


@tool
def calculator(expression: str) -> str:
    """
    Evaluate a basic math expression like '48271 * 9832' or '(5 + 3) / 2'.

    Use this for arithmetic instead of guessing.
    Only numbers and the operators + - * / ( ) . are allowed.
    """
    allowed = set("0123456789+-*/(). ")

    # Reject anything suspicious
    if not set(expression).issubset(allowed):
        return "Error: only numbers and + - * / ( ) . are allowed."

    try:
        # Evaluate safely by removing access to built-ins
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception as e:
        return f"Error: {e}"


# Only for testing
if __name__ == "__main__":
    print(calculator.invoke({"expression": "48271 * 9832"}))
    print(calculator.invoke({"expression": "(5 + 3) / 2"}))
    print(calculator.invoke({"expression": "2 ** 3"}))
    print(calculator.invoke({"expression": "__import__('os')"}))