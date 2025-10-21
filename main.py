import sys

from Interpreter import Interpreter
from Parser import Parser
from Lexer import Lexer


def repl():
    while True:
        try:
            source_code = input('>')
            run(source_code)
        except EOFError:
            break
        except ValueError as exc:
            print(exc)

def run_file(path:str):
    with open(path,'r') as f:
        run(f.read())

def run(source_code:str):
    lexer=Lexer(source_code)
    tokens=lexer.scan()
    parser=Parser(tokens)
    statements=parser.parser()
    interpreter=Interpreter(statements)
    for result in interpreter.calculator():
        print(result)

def main():
    if len(sys.argv)==1:##直接解释
        repl()
    elif len(sys.argv)==2:##处理文件
        run_file(sys.argv[1])
    else:
        print("Undefine option")


































if __name__ == "__main__":
    main()