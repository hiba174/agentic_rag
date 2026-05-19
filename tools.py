from langchain_core.tools import tool
import math


@tool
def calculator(expression: str) -> str:
    """Calculatrice simple sécurisée."""
    try:
        allowed = {
            "sqrt": math.sqrt,
            "pow": pow,
            "abs": abs
        }

        return str(eval(expression, {"__builtins__": {}}, allowed))

    except Exception as e:
        return f"Erreur: {str(e)}"