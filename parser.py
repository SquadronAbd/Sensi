from typing import List
from lexer import Token
import ast_nodes as ast

class ParseError(Exception):
    pass

class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0

    def current_token(self) -> Token:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1] # return EOF

    def consume(self, expected_type: str) -> Token:
        tok = self.current_token()
        if tok.type == expected_type:
            self.pos += 1
            return tok
        raise ParseError(f"Expected {expected_type}, got {tok.type} at line {tok.line}")

    def parse(self) -> ast.ProgramNode:
        statements = self.parse_statement_list()
        self.consume('EOF')
        return ast.ProgramNode(statements)

    def parse_statement_list(self) -> List[ast.ASTNode]:
        statements = []
        while self.current_token().type not in ('EOF', 'RBRACKET'):
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
        return statements

    def parse_statement(self) -> ast.ASTNode:
        tok = self.current_token()
        
        if tok.type == 'MOVE':
            self.consume('MOVE')
            expr = self.parse_expr()
            return ast.MoveNode(expr)
            
        elif tok.type == 'TURN':
            self.consume('TURN')
            expr = self.parse_expr()
            return ast.TurnNode(expr)
            
        elif tok.type == 'SET_POS':
            self.consume('SET_POS')
            self.consume('LPAREN')
            x = self.parse_expr()
            self.consume('COMMA')
            y = self.parse_expr()
            self.consume('RPAREN')
            return ast.SetPosNode(x, y)
            
        elif tok.type == 'COLOR':
            self.consume('COLOR')
            color_name_tok = self.consume('IDENT')
            return ast.ColorNode(color_name_tok.value)
            
        elif tok.type == 'RECT':
            self.consume('RECT')
            self.consume('LPAREN')
            x1 = self.parse_expr()
            self.consume('COMMA')
            y1 = self.parse_expr()
            self.consume('RPAREN')
            self.consume('LPAREN')
            x2 = self.parse_expr()
            self.consume('COMMA')
            y2 = self.parse_expr()
            self.consume('RPAREN')
            return ast.RectNode(x1, y1, x2, y2)
            
        elif tok.type == 'REPEAT':
            self.consume('REPEAT')
            count = self.parse_expr()
            self.consume('LBRACKET')
            body = self.parse_statement_list()
            self.consume('RBRACKET')
            return ast.RepeatNode(count, body)
            
        elif tok.type == 'IF':
            self.consume('IF')
            self.consume('ON_COLOR')
            color_name_tok = self.consume('IDENT')
            self.consume('LBRACKET')
            body = self.parse_statement_list()
            self.consume('RBRACKET')
            return ast.IfOnColorNode(color_name_tok.value, body)
            
        else:
            raise ParseError(f"Unexpected token {tok.type} '{tok.value}' at line {tok.line}")

    def parse_expr(self) -> ast.ASTNode:
        node = self.parse_term()
        
        while self.current_token().type in ('PLUS', 'MINUS'):
            op = self.current_token().type
            self.consume(op)
            right = self.parse_term()
            node = ast.BinOpNode(node, op, right)
            
        return node

    def parse_term(self) -> ast.ASTNode:
        node = self.parse_factor()
        
        while self.current_token().type in ('MUL', 'DIV'):
            op = self.current_token().type
            self.consume(op)
            right = self.parse_factor()
            node = ast.BinOpNode(node, op, right)
            
        return node

    def parse_factor(self) -> ast.ASTNode:
        tok = self.current_token()
        
        if tok.type == 'NUMBER':
            self.consume('NUMBER')
            return ast.NumberNode(tok.value)
        elif tok.type == 'LPAREN':
            self.consume('LPAREN')
            node = self.parse_expr()
            self.consume('RPAREN')
            return node
        elif tok.type == 'MINUS':
            self.consume('MINUS')
            node = self.parse_factor()
            # Handle negative numbers as 0 - node
            return ast.BinOpNode(ast.NumberNode(0), 'MINUS', node)
            
        raise ParseError(f"Expected number or '(', got {tok.type} at line {tok.line}")
