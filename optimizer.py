import ast_nodes as ast

class Optimizer:
    """
    Performs constant folding on the AST.
    e.g. 50 + 50 -> 100
    """
    def optimize(self, node: ast.ASTNode) -> ast.ASTNode:
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node: ast.ASTNode) -> ast.ASTNode:
        return node

    def visit_ProgramNode(self, node: ast.ProgramNode) -> ast.ProgramNode:
        optimized_stmts = [self.optimize(stmt) for stmt in node.statements]
        return ast.ProgramNode(optimized_stmts)

    def visit_MoveNode(self, node: ast.MoveNode) -> ast.MoveNode:
        return ast.MoveNode(self.optimize(node.distance))

    def visit_TurnNode(self, node: ast.TurnNode) -> ast.TurnNode:
        return ast.TurnNode(self.optimize(node.angle))

    def visit_SetPosNode(self, node: ast.SetPosNode) -> ast.SetPosNode:
        return ast.SetPosNode(self.optimize(node.x), self.optimize(node.y))

    def visit_ColorNode(self, node: ast.ColorNode) -> ast.ColorNode:
        return node

    def visit_RectNode(self, node: ast.RectNode) -> ast.RectNode:
        return ast.RectNode(
            self.optimize(node.x1),
            self.optimize(node.y1),
            self.optimize(node.x2),
            self.optimize(node.y2)
        )

    def visit_RepeatNode(self, node: ast.RepeatNode) -> ast.RepeatNode:
        optimized_count = self.optimize(node.count)
        optimized_body = [self.optimize(stmt) for stmt in node.body]
        return ast.RepeatNode(optimized_count, optimized_body)

    def visit_IfOnColorNode(self, node: ast.IfOnColorNode) -> ast.IfOnColorNode:
        optimized_body = [self.optimize(stmt) for stmt in node.body]
        return ast.IfOnColorNode(node.color_name, optimized_body)

    def visit_BinOpNode(self, node: ast.BinOpNode) -> ast.ASTNode:
        # Optimize children first
        left_opt = self.optimize(node.left)
        right_opt = self.optimize(node.right)
        
        # If both children are numbers, perform constant folding
        if isinstance(left_opt, ast.NumberNode) and isinstance(right_opt, ast.NumberNode):
            if node.op == 'PLUS':
                return ast.NumberNode(left_opt.value + right_opt.value)
            elif node.op == 'MINUS':
                return ast.NumberNode(left_opt.value - right_opt.value)
            elif node.op == 'MUL':
                return ast.NumberNode(left_opt.value * right_opt.value)
            elif node.op == 'DIV':
                if right_opt.value != 0:
                    return ast.NumberNode(left_opt.value / right_opt.value)
                # Keep division by zero as is to throw an error during runtime or semantics,
                # though realistically could throw error here.
        
        # Cannot fully fold, return node with optimized children
        return ast.BinOpNode(left_opt, node.op, right_opt)

    def visit_NumberNode(self, node: ast.NumberNode) -> ast.NumberNode:
        return node
