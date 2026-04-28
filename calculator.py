"""
NexVoice AI OS - Calculator Tool
Advanced calculation with expression parsing
"""

import re
import math
import ast
import operator

class CalculatorTool:
    """Safe mathematical expression evaluator"""

    def __init__(self):
        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.USub: operator.neg,
        }
        self.functions = {
            'sqrt': math.sqrt,
            'sin': math.sin,
            'cos': math.cos,
            'tan': math.tan,
            'log': math.log,
            'log10': math.log10,
            'abs': abs,
            'round': round,
            'factorial': math.factorial,
        }

    def execute(self, text: str) -> str:
        """Extract and calculate mathematical expression"""
        # Try to extract expression from text
        expression = self._extract_expression(text)

        if not expression:
            return "I couldn't find a mathematical expression. Try: 'calculate 5 + 3' or 'what is 10 * 2'"

        try:
            result = self._safe_eval(expression)
            return f"The result of {expression} is {result}"
        except Exception as e:
            return f"I couldn't calculate that. Error: {str(e)}"

    def _extract_expression(self, text: str) -> str:
        """Extract math expression from text"""
        # Remove words and keep math
        text = text.lower()
        text = text.replace("calculate", "").replace("what is", "").replace("compute", "")
        text = text.replace("plus", "+").replace("minus", "-").replace("times", "*").replace("multiplied by", "*")
        text = text.replace("divided by", "/").replace("over", "/")

        # Find math expression
        match = re.search(r'[\d\+\-\*\/\^\(\)\.\s]+', text)
        if match:
            expr = match.group().strip()
            if expr and any(c.isdigit() for c in expr):
                return expr
        return ""

    def _safe_eval(self, expression: str):
        """Safely evaluate mathematical expression"""
        expression = expression.replace("^", "**")
        tree = ast.parse(expression, mode='eval')
        return self._eval_node(tree.body)

    def _eval_node(self, node):
        if isinstance(node, ast.Num):
            return node.n
        elif isinstance(node, ast.BinOp):
            left = self._eval_node(node.left)
            right = self._eval_node(node.right)
            op_type = type(node.op)
            if op_type in self.operators:
                return self.operators[op_type](left, right)
            else:
                raise ValueError(f"Unsupported operator: {op_type}")
        elif isinstance(node, ast.UnaryOp):
            operand = self._eval_node(node.operand)
            op_type = type(node.op)
            if op_type in self.operators:
                return self.operators[op_type](operand)
            else:
                raise ValueError(f"Unsupported unary operator: {op_type}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in self.functions:
                args = [self._eval_node(arg) for arg in node.args]
                return self.functions[node.func.id](*args)
            else:
                raise ValueError(f"Unsupported function: {node.func.id if hasattr(node.func, 'id') else 'unknown'}")
        else:
            raise ValueError(f"Unsupported expression type: {type(node)}")
