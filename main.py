import sys
import argparse

from lexer import Lexer, LexerError
from parser import Parser, ParseError
from semantic import SemanticAnalyzer, SemanticError
from optimizer import Optimizer
from renderer import Renderer
from interpreter import Interpreter, InterpreterError

def main():
    argparser = argparse.ArgumentParser(description="SensiPath DSL Compiler & Interpreter")
    argparser.add_argument("file", help="Path to the .sp source file")
    argparser.add_argument("--optimize", action="store_true", help="Enable constant folding optimization")
    args = argparser.parse_args()

    # Read source file
    try:
        with open(args.file, 'r') as f:
            code = f.read()
    except FileNotFoundError:
        print(f"Error: File '{args.file}' not found.")
        sys.exit(1)

    print("--- SensiPath Execution ---")
    
    try:
        # Phase 1: Lexical Analysis
        print("Lexing...")
        lexer = Lexer(code)
        tokens = lexer.tokenize()
        
        # Phase 2: Syntax Analysis
        print("Parsing...")
        parser = Parser(tokens)
        ast = parser.parse()
        
        # Phase 3: Semantic Analysis
        print("Semantic Analysis...")
        semantic_analyzer = SemanticAnalyzer()
        semantic_analyzer.analyze(ast)
        
        # Phase 4: Optimization
        if args.optimize:
            print("Optimizing AST...")
            optimizer = Optimizer()
            ast = optimizer.optimize(ast)
        
        # Phase 5: Interpretation & Rendering
        print("Initializing Renderer...")
        renderer = Renderer(width=800, height=600)
        
        print("Executing AST...")
        interpreter = Interpreter(renderer)
        interpreter.execute(ast)
        
        print("Execution complete. Close the window to exit.")
        renderer.wait_for_close()
        
    except LexerError as e:
        print(f"Lexer Error: {e}")
    except ParseError as e:
        print(f"Parse Error: {e}")
    except SemanticError as e:
        print(f"Semantic Error: {e}")
    except InterpreterError as e:
        print(f"Interpreter Error: {e}")
    except Exception as e:
        print(f"Runtime Error: {e}")

if __name__ == "__main__":
    main()
