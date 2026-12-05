import re
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)


class ComplexNumberEngine:
    """Handles complex-number and phasor calculations."""

    def __init__(self):
        self.transformations = standard_transformations + (
            implicit_multiplication_application,
            convert_xor,
        )

    def parse(self, expression: str):
        """Convert user input into a SymPy complex expression."""
        expression = expression.strip()
        if not expression:
            raise ValueError("Please enter a complex number.")

        expression = (
            expression.replace("×", "*")
            .replace("÷", "/")
            .replace("−", "-")
            .replace("^", "**")
            .replace("π", "pi")
        )

        # Replace standalone 'i' or '4i' without corrupting 'pi', 'sin', etc.
        expression = re.sub(r"(?<![a-zA-Z])i(?![a-zA-Z])", "I", expression)

        local_dict = {
            "I": sp.I,
            "pi": sp.pi,
            "e": sp.E,
            "sin": sp.sin,
            "cos": sp.cos,
            "tan": sp.tan,
            "sqrt": sp.sqrt,
            "exp": sp.exp,
        }

        return parse_expr(
            expression,
            local_dict=local_dict,
            transformations=self.transformations,
        )

    def rectangular_form(self, expression: str):
        z = self.parse(expression)
        real_part, imaginary_part = z.as_real_imag()
        return sp.simplify(real_part), sp.simplify(imaginary_part)

    def magnitude(self, expression: str):
        z = self.parse(expression)
        return sp.simplify(sp.Abs(z))

    def phase_radians(self, expression: str):
        z = sp.simplify(self.parse(expression))
        if z == 0:
            return sp.Integer(0)
        return sp.arg(z)

    def phase_degrees(self, expression: str):
        angle = self.phase_radians(expression)
        return sp.N(angle * 180 / sp.pi, 12)

    def polar_form(self, expression: str):
        return self.magnitude(expression), self.phase_degrees(expression)

    def get_details(self, expression: str):
        z = sp.simplify(self.parse(expression))
        real_part, imaginary_part = z.as_real_imag()
        magnitude = sp.Abs(z)
        phase_radians = sp.Integer(0) if z == 0 else sp.arg(z)
        phase_degrees = sp.N(phase_radians * 180 / sp.pi, 12)

        return {
            "expression": z,
            "real": sp.simplify(real_part),
            "imaginary": sp.simplify(imaginary_part),
            "magnitude": sp.simplify(magnitude),
            "phase_radians": phase_radians,
            "phase_degrees": phase_degrees,
        }

    def format_complex(self, expression: str):
        z = sp.simplify(self.parse(expression))
        real_part, imaginary_part = z.as_real_imag()
        real_part = sp.simplify(real_part)
        imaginary_part = sp.simplify(imaginary_part)

        if imaginary_part == 0:
            return str(real_part)
        if real_part == 0:
            if imaginary_part == 1:
                return "i"
            if imaginary_part == -1:
                return "-i"
            return f"{imaginary_part}i"

        if imaginary_part > 0:
            return f"{real_part} + i" if imaginary_part == 1 else f"{real_part} + {imaginary_part}i"
        return f"{real_part} - i" if imaginary_part == -1 else f"{real_part} - {sp.Abs(imaginary_part)}i"

    def format_polar(self, expression: str):
        magnitude = sp.N(self.magnitude(expression), 10)
        phase = sp.N(self.phase_degrees(expression), 8)
        return f"{magnitude} ∠ {phase}°"

    def get_plot_coordinates(self, expression: str):
        real_part, imaginary_part = self.rectangular_form(expression)
        return float(sp.N(real_part)), float(sp.N(imaginary_part))