from assembler.lexer import Lexer
from assembler.parser import Parser

from vm.cpu import CPU



source = open(
    "programs/hello.qasmx"
).read()



lexer = Lexer()

tokens = lexer.tokenize(
    source
)



parser = Parser()

program = parser.parse(
    tokens
)



cpu = CPU()

cpu.load(
    program,
    parser.labels
)


cpu.run()