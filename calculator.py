"""A command-line calculator that safely evaluates math expressions.

Instead of using eval() (which can run arbitrary code), expressions are parsed
with Python's ast module and only whitelisted operations are allowed.

Usage:
    python calculator.py                 # interactive mode
    python calculator.py "2 * (3 + 4)"   # one-off calculation
"""

import ast
import math
import operator
import sys

# Operators the calculator is allowed to run.
BINARY_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}

# Functions and constants the calculator is allowed to use.
FUNCTIONS = {
    "sqrt": math.sqrt,
    "abs": abs,
    "round": round,
    "floor": math.floor,
    "ceil": math.ceil,
    "log": math.log,
    "log10": math.log10,
    "min": min,
    "max": max,
}
CONSTANTS = {
    "pi": math.pi,
    "e": math.e,
}

# Stops absurd requests like 9**9**9 from freezing the program.
MAX_RESULT_BITS = 100_000

HELP_TEXT = """\
Type a math expression and press Enter.

  Operators : + - * / // % **  and ( )
  Functions : sqrt, abs, round, floor, ceil, log, log10, min, max
  Constants : pi, e
  ans       : the result of your previous calculation

Commands: help, history, clear, quit
"""


class CalculatorError(Exception):
    """Raised when an expression is invalid or cannot be calculated."""


def evaluate(expression, variables=None):
    """Evaluate a math expression string and return the numeric result.

    Raises CalculatorError for anything invalid or unsupported.
    """
    if expression is None or not expression.strip():
        raise CalculatorError("Empty expression.")
    try:
        tree = ast.parse(expression.strip(), mode="eval")
    except SyntaxError:
        raise CalculatorError("Invalid expression syntax.") from None
    return _eval_node(tree.body, variables or {})


def _eval_node(node, variables):
    """Recursively evaluate one node of the parsed expression."""
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)):
            raise CalculatorError("Only numbers are allowed.")
        return node.value

    if isinstance(node, ast.BinOp):
        op = BINARY_OPS.get(type(node.op))
        if op is None:
            raise CalculatorError("Unsupported operator.")
        left = _eval_node(node.left, variables)
        right = _eval_node(node.right, variables)
        return _apply_binary(op, type(node.op), left, right)

    if isinstance(node, ast.UnaryOp):
        op = UNARY_OPS.get(type(node.op))
        if op is None:
            raise CalculatorError("Unsupported operator.")
        return op(_eval_node(node.operand, variables))

    if isinstance(node, ast.Name):
        if node.id in variables:
            return variables[node.id]
        if node.id in CONSTANTS:
            return CONSTANTS[node.id]
        raise CalculatorError(f"Unknown name: '{node.id}'.")

    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name) or node.keywords:
            raise CalculatorError("Only simple function calls are allowed.")
        func = FUNCTIONS.get(node.func.id)
        if func is None:
            raise CalculatorError(f"Unknown function: '{node.func.id}'.")
        args = [_eval_node(arg, variables) for arg in node.args]
        try:
            return _check_real(func(*args))
        except (ValueError, TypeError, OverflowError):
            raise CalculatorError(f"Invalid input for {node.func.id}().") from None

    raise CalculatorError("Unsupported expression.")


def _apply_binary(op, op_type, left, right):
    """Apply a binary operator with friendly error handling."""
    if op_type is ast.Pow and _pow_too_large(left, right):
        raise CalculatorError("Result is too large to calculate.")
    try:
        result = op(left, right)
    except ZeroDivisionError:
        raise CalculatorError("Cannot divide by zero.") from None
    except OverflowError:
        raise CalculatorError("Result is too large to calculate.") from None
    return _check_real(result)


def _pow_too_large(base, exponent):
    """Return True if an integer power would be unreasonably big."""
    if isinstance(base, int) and isinstance(exponent, int) and exponent > 0:
        return base.bit_length() * exponent > MAX_RESULT_BITS
    return False


def _check_real(value):
    """Reject complex results, such as (-8) ** 0.5."""
    if isinstance(value, complex):
        raise CalculatorError("Result is not a real number.")
    return value


def format_result(value):
    """Format a number for display: 5.0 -> '5', 0.30000000000000004 -> '0.3'."""
    if isinstance(value, float):
        if value.is_integer():
            return str(int(value))
        return f"{value:.10g}"
    return str(value)


def run_interactive():
    """Run the calculator as an interactive prompt."""
    print("Python Calculator. Type 'help' for options or 'quit' to exit.")
    history = []
    ans = 0

    while True:
        try:
            line = input("calc> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not line:
            continue

        command = line.lower()
        if command in {"quit", "exit", "q"}:
            break
        if command == "help":
            print(HELP_TEXT)
            continue
        if command == "history":
            if history:
                print("\n".join(history))
            else:
                print("No calculations yet.")
            continue
        if command == "clear":
            history.clear()
            print("History cleared.")
            continue

        try:
            result = evaluate(line, {"ans": ans})
        except CalculatorError as error:
            print(f"Error: {error}")
            continue

        ans = result
        text = format_result(result)
        history.append(f"{line} = {text}")
        print(text)


def main():
    """Entry point: one-off calculation from arguments, or interactive mode."""
    if len(sys.argv) > 1:
        expression = " ".join(sys.argv[1:])
        try:
            print(format_result(evaluate(expression)))
        except CalculatorError as error:
            print(f"Error: {error}", file=sys.stderr)
            sys.exit(1)
    else:
        run_interactive()


if __name__ == "__main__":
    main()
