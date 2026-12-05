import numpy as np
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)


class GraphEngine:
    """Handles mathematical function evaluation for 2D graphing."""

    def __init__(self):
        self.x = sp.Symbol("x")
        self.transformations = standard_transformations + (
            implicit_multiplication_application,
            convert_xor,
        )

    def prepare_expression(self, expression: str) -> str:
        expression = expression.strip()
        replacements = {
            "×": "*",
            "÷": "/",
            "−": "-",
            "π": "pi",
            "√": "sqrt",
        }
        for old, new in replacements.items():
            expression = expression.replace(old, new)
        return expression

    def evaluate(self, expression: str, x_values):
        expression = self.prepare_expression(expression)

        local_dict = {
            "x": self.x,
            "pi": sp.pi,
            "e": sp.E,
            "sqrt": sp.sqrt,
            "sin": sp.sin,
            "cos": sp.cos,
            "tan": sp.tan,
            "asin": sp.asin,
            "acos": sp.acos,
            "atan": sp.atan,
            "sinh": sp.sinh,
            "cosh": sp.cosh,
            "tanh": sp.tanh,
            "log": lambda val: sp.log(val, 10),
            "ln": sp.log,
            "exp": sp.exp,
            "abs": sp.Abs,
        }

        expr = parse_expr(
            expression,
            local_dict=local_dict,
            transformations=self.transformations,
        )

        func = sp.lambdify(self.x, expr, modules=["numpy"])
        return func(x_values)

    def generate_graph_data(
        self,
        expression: str,
        x_min: float = -10,
        x_max: float = 10,
        points: int = 1000,
    ):
        x_values = np.linspace(float(x_min), float(x_max), int(points))

        try:
            with np.errstate(all="ignore"):
                y_values = self.evaluate(expression, x_values)
                y_values = np.asarray(y_values, dtype=float)

                # Broadcast scalar results (e.g., y = 5) to match x_values shape
                if y_values.ndim == 0:
                    y_values = np.full_like(x_values, float(y_values), dtype=float)

                y_values[~np.isfinite(y_values)] = np.nan

            return x_values, y_values

        except Exception as exc:
            raise ValueError(f"Unable to evaluate expression: {exc}") from exc