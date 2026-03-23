import ast
import math
import operator
import re


_ALLOWED_BIN_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_ALLOWED_UNARY_OPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def is_math_question(question: str) -> bool:
    q = question.lower()
    has_number = bool(re.search(r"\d", q))
    has_operator = bool(re.search(r"[+\-*/%^×÷]", q)) or any(
        token in q for token in ["times", "multiplied", "divide", "div", "log", "factorial"]
    )
    return has_number and has_operator


def _normalize_expression(question: str) -> str:
    expr = question.lower().strip()
    expr = expr.replace("what is", " ").replace("?", " ").replace("=", " ")
    expr = expr.replace("×", "*").replace("÷", "/")
    expr = re.sub(r"\b(times|multiplied by)\b", "*", expr)
    expr = re.sub(r"\b(divide by|divided by|divide|div)\b", "/", expr)
    expr = expr.replace("^", "**")

    # log 100 -> log(100)
    expr = re.sub(r"\blog\s*\(?\s*([\d.]+)\s*\)?", r"log(\1)", expr)

    # 5! -> factorial(5)
    expr = re.sub(r"(\d+)\s*!", r"factorial(\1)", expr)

    # keep only safe expression chars/tokens
    expr = re.sub(r"[^0-9a-z+\-*/%().,\s]", " ", expr)
    expr = re.sub(r"\s+", " ", expr).strip()
    return expr


def _safe_eval(node):
    if isinstance(node, ast.Expression):
        return _safe_eval(node.body)
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BIN_OPS:
        return _ALLOWED_BIN_OPS[type(node.op)](_safe_eval(node.left), _safe_eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in _ALLOWED_UNARY_OPS:
        return _ALLOWED_UNARY_OPS[type(node.op)](_safe_eval(node.operand))
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        if node.func.id == "log" and len(node.args) == 1:
            return math.log10(_safe_eval(node.args[0]))
        if node.func.id == "factorial" and len(node.args) == 1:
            value = _safe_eval(node.args[0])
            return math.factorial(int(value))
    raise ValueError("Unsupported expression")


def solve_math_question(question: str):
    """
    Extract math expression and return result.
    """
    expression = _normalize_expression(question)
    if not expression:
        raise ValueError("No arithmetic expression found")

    tree = ast.parse(expression, mode="eval")
    result = _safe_eval(tree)
    if isinstance(result, float) and result.is_integer():
        return int(result)
    return round(float(result), 6) if isinstance(result, float) else result
