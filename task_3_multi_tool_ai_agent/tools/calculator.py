
"""
Calculator Tool
Performs safe arithmetic operations for the AI agent.
"""

import ast
import operator


# Supported arithmetic operations
OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression: str) -> str:
    """
    Safely evaluate a basic mathematical expression.

    Supported:
    Addition, subtraction, multiplication, division,
    exponentiation, modulo and parentheses.
    """

    try:
        tree = ast.parse(expression, mode="eval")

        def evaluate(node):
            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            if isinstance(node, ast.Constant):
                if isinstance(node.value, (int, float)):
                    return node.value
                raise ValueError("Only numeric values are allowed.")

            if isinstance(node, ast.BinOp):
                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported arithmetic operation.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                if isinstance(node.op, ast.Pow) and abs(right) > 10:
                    raise ValueError("Exponent is too large.")

                result = operation(left, right)

                if abs(result) > 1e100:
                    raise ValueError("Result is too large.")

                return result

            if isinstance(node, ast.UnaryOp):
                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported unary operation.")

                return operation(evaluate(node.operand))

            raise ValueError("Invalid mathematical expression.")

        result = evaluate(tree)

        return f"Calculation result: {result}"

    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."

    except (SyntaxError, ValueError, TypeError, OverflowError) as error:
        return f"Calculation error: {error}"
