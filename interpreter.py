import ast_nodes as ast
from renderer import Renderer

class InterpreterError(Exception):
    pass

class Interpreter:
    def __init__(self, renderer: Renderer):
        self.renderer = renderer

    def execute(self, node: ast.ASTNode):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node: ast.ASTNode):
        raise InterpreterError(f"No visit_{type(node).__name__} method defined")

    def visit_ProgramNode(self, node: ast.ProgramNode):
        for stmt in node.statements:
            self.execute(stmt)

    def visit_MoveNode(self, node: ast.MoveNode):
        distance = self.eval_expr(node.distance)
        self.renderer.move(distance)

    def visit_TurnNode(self, node: ast.TurnNode):
        angle = self.eval_expr(node.angle)
        self.renderer.turn(angle)

    def visit_SetPosNode(self, node: ast.SetPosNode):
        x = self.eval_expr(node.x)
        y = self.eval_expr(node.y)
        self.renderer.set_pos(x, y)

    def visit_ColorNode(self, node: ast.ColorNode):
        self.renderer.set_color(node.color_name)

    def visit_RectNode(self, node: ast.RectNode):
        x1 = self.eval_expr(node.x1)
        y1 = self.eval_expr(node.y1)
        x2 = self.eval_expr(node.x2)
        y2 = self.eval_expr(node.y2)
        self.renderer.draw_rect(x1, y1, x2, y2)

    def visit_RepeatNode(self, node: ast.RepeatNode):
        count = int(self.eval_expr(node.count))
        for _ in range(count):
            for stmt in node.body:
                self.execute(stmt)

    def visit_IfOnColorNode(self, node: ast.IfOnColorNode):
        if self.renderer.is_on_color(node.color_name):
            for stmt in node.body:
                self.execute(stmt)

    def eval_expr(self, node: ast.ASTNode) -> float:
        if isinstance(node, ast.NumberNode):
            return node.value
        elif isinstance(node, ast.BinOpNode):
            left = self.eval_expr(node.left)
            right = self.eval_expr(node.right)
            if node.op == 'PLUS':
                return left + right
            elif node.op == 'MINUS':
                return left - right
            elif node.op == 'MUL':
                return left * right
            elif node.op == 'DIV':
                if right == 0:
                    raise InterpreterError("Division by zero")
                return left / right
        raise InterpreterError(f"Cannot evaluate expression node type {type(node).__name__}")
