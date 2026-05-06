from typing import List, Any

class ASTNode:
    pass

class NumberNode(ASTNode):
    def __init__(self, value: float):
        self.value = value

    def __repr__(self):
        return f"Number({self.value})"

class BinOpNode(ASTNode):
    def __init__(self, left: ASTNode, op: str, right: ASTNode):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self):
        return f"BinOp({self.left}, {self.op}, {self.right})"

class MoveNode(ASTNode):
    def __init__(self, distance: ASTNode):
        self.distance = distance

    def __repr__(self):
        return f"Move({self.distance})"

class TurnNode(ASTNode):
    def __init__(self, angle: ASTNode):
        self.angle = angle

    def __repr__(self):
        return f"Turn({self.angle})"

class SetPosNode(ASTNode):
    def __init__(self, x: ASTNode, y: ASTNode):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"SetPos({self.x}, {self.y})"

class ColorNode(ASTNode):
    def __init__(self, color_name: str):
        self.color_name = color_name

    def __repr__(self):
        return f"Color('{self.color_name}')"

class RectNode(ASTNode):
    def __init__(self, x1: ASTNode, y1: ASTNode, x2: ASTNode, y2: ASTNode):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def __repr__(self):
        return f"Rect({self.x1}, {self.y1}, {self.x2}, {self.y2})"

class RepeatNode(ASTNode):
    def __init__(self, count: ASTNode, body: List[ASTNode]):
        self.count = count
        self.body = body

    def __repr__(self):
        return f"Repeat({self.count}, {self.body})"

class IfOnColorNode(ASTNode):
    def __init__(self, color_name: str, body: List[ASTNode]):
        self.color_name = color_name
        self.body = body

    def __repr__(self):
        return f"IfOnColor('{self.color_name}', {self.body})"

class ProgramNode(ASTNode):
    def __init__(self, statements: List[ASTNode]):
        self.statements = statements

    def __repr__(self):
        return f"Program({self.statements})"
