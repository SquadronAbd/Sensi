import ast_nodes as ast

class SemanticError(Exception):
    pass

class SemanticAnalyzer:
    def __init__(self):
        # We can store known variables here if variables are added.
        self.symbol_table = {}
        
        # Valid colors can be predefined to catch typos at compile time.
        self.valid_colors = {
            'RED', 'GREEN', 'BLUE', 'BLACK', 'WHITE', 
            'YELLOW', 'CYAN', 'MAGENTA', 'GRAY', 'ORANGE'
        }

    def analyze(self, node: ast.ASTNode):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        visitor(node)

    def generic_visit(self, node: ast.ASTNode):
        raise SemanticError(f"No visit_{type(node).__name__} method defined")

    def visit_ProgramNode(self, node: ast.ProgramNode):
        for stmt in node.statements:
            self.analyze(stmt)

    def visit_MoveNode(self, node: ast.MoveNode):
        self.analyze(node.distance)

    def visit_TurnNode(self, node: ast.TurnNode):
        self.analyze(node.angle)

    def visit_SetPosNode(self, node: ast.SetPosNode):
        self.analyze(node.x)
        self.analyze(node.y)

    def visit_ColorNode(self, node: ast.ColorNode):
        if node.color_name not in self.valid_colors:
            raise SemanticError(f"Unknown color: {node.color_name}")

    def visit_RectNode(self, node: ast.RectNode):
        self.analyze(node.x1)
        self.analyze(node.y1)
        self.analyze(node.x2)
        self.analyze(node.y2)

    def visit_RepeatNode(self, node: ast.RepeatNode):
        self.analyze(node.count)
        for stmt in node.body:
            self.analyze(stmt)

    def visit_IfOnColorNode(self, node: ast.IfOnColorNode):
        if node.color_name not in self.valid_colors:
            raise SemanticError(f"Unknown color in IF ON_COLOR: {node.color_name}")
        for stmt in node.body:
            self.analyze(stmt)

    def visit_BinOpNode(self, node: ast.BinOpNode):
        self.analyze(node.left)
        self.analyze(node.right)

    def visit_NumberNode(self, node: ast.NumberNode):
        pass
