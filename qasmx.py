from assembler.lexer import Lexer
from assembler.parser import Parser
from assembler.compiler import compile

from vm.loader import BinaryReader
from vm.cpu import CPU

source = open(
    "programs/test.qasmx"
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

compile(
    program,
    "program.qxb"
)