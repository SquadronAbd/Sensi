import re
from typing import List, Tuple, Any

class Token:
    def __init__(self, type_: str, value: Any, line: int):
        self.type = type_
        self.value = value
        self.line = line

    def __repr__(self):
        return f"Token({self.type}, {self.value})"

class LexerError(Exception):
    pass

class Lexer:
    # Token specification
    TOKEN_SPECIFICATION = [
        ('NUMBER',   r'\d+(\.\d*)?'),  # Integer or decimal number
        ('IDENT',    r'[A-Za-z_][A-Za-z0-9_]*'), # Identifiers and keywords
        ('PLUS',     r'\+'),           # Addition operator
        ('MINUS',    r'-'),            # Subtraction operator
        ('MUL',      r'\*'),           # Multiplication operator
        ('DIV',      r'/'),            # Division operator
        ('LPAREN',   r'\('),           # Left Parenthesis
        ('RPAREN',   r'\)'),           # Right Parenthesis
        ('LBRACKET', r'\['),           # Left Bracket
        ('RBRACKET', r'\]'),           # Right Bracket
        ('COMMA',    r','),            # Comma
        ('NEWLINE',  r'\n'),           # Line endings
        ('SKIP',     r'[ \t]+'),       # Skip over spaces and tabs
        ('COMMENT',  r'#.*'),          # Comments
        ('MISMATCH', r'.'),            # Any other character
    ]

    KEYWORDS = {
        'MOVE', 'TURN', 'SET_POS', 'COLOR', 'RECT', 'REPEAT', 'IF', 'ON_COLOR'
    }

    def __init__(self, code: str):
        self.code = code
        self.tokens: List[Token] = []
        
    def tokenize(self) -> List[Token]:
        tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in self.TOKEN_SPECIFICATION)
        line_num = 1
        
        for mo in re.finditer(tok_regex, self.code):
            kind = mo.lastgroup
            value = mo.group()
            
            if kind == 'NUMBER':
                value = float(value) if '.' in value else int(value)
                self.tokens.append(Token(kind, value, line_num))
            elif kind == 'IDENT':
                if value in self.KEYWORDS:
                    kind = value  # Use keyword as token type
                # For simplicity, treat colors or other raw names as IDENT
                self.tokens.append(Token(kind, value, line_num))
            elif kind in ('PLUS', 'MINUS', 'MUL', 'DIV', 'LPAREN', 'RPAREN', 'LBRACKET', 'RBRACKET', 'COMMA'):
                self.tokens.append(Token(kind, value, line_num))
            elif kind == 'NEWLINE':
                line_num += 1
            elif kind == 'SKIP' or kind == 'COMMENT':
                continue
            elif kind == 'MISMATCH':
                raise LexerError(f"Unexpected character {value!r} on line {line_num}")
                
        self.tokens.append(Token('EOF', '', line_num))
        return self.tokens

if __name__ == '__main__':
    # Simple test
    code = "MOVE 50 + 50\n IF ON_COLOR RED [ TURN 90 ]"
    lexer = Lexer(code)
    for tok in lexer.tokenize():
        print(tok)
