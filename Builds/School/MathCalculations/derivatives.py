import os
import ast
import operator

import sympy as sym

TR = os.environ.get("PYTHONCITY_LANG") == "tr"



operations = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}
constants = {"pi": sym.pi, "E": sym.E, "I": sym.I, "oo": sym.oo}


def expression(node):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return sym.sympify(node.value)
    if isinstance(node, ast.Name):
        return constants.get(node.id, sym.Symbol(node.id))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        value = expression(node.operand)
        return -value if isinstance(node.op, ast.USub) else value
    if isinstance(node, ast.BinOp) and type(node.op) in operations:
        return operations[type(node.op)](expression(node.left), expression(node.right))
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
        name = node.func.id
        function = getattr(sym, name, None)
        if name == "sqrt":
            function = sym.sqrt
        elif not isinstance(function, sym.FunctionClass):
            function = sym.Function(name)
        return function(*(expression(arg) for arg in node.args))
    raise ValueError("Expected a mathematical expression")


if __name__ == "__main__":
    formula = input("x değişkenli bir fonksiyon girin: " if TR else "Enter a function in terms of x: ").strip()
    try:
        parsed = ast.parse(formula.replace("^", "**"), mode="eval")
        print(sym.diff(expression(parsed.body), sym.Symbol("x")))
    except (SyntaxError, ValueError, TypeError, ArithmeticError):
        print("x değişkenli geçerli bir ifade girin." if TR else "Please enter a valid mathematical expression in x.")
