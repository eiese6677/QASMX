import sys

from assembler.lexer import Lexer
from assembler.parser import Parser
from assembler.compiler import compile

from vm.loader import BinaryReader
from vm.cpu import CPU



def build(source, output):

    with open(source) as f:

        code = f.read()


    lexer = Lexer()

    tokens = lexer.tokenize(
        code
    )


    parser = Parser()

    program = parser.parse(
        tokens
    )


    compile(
        program,
        output,
        parser.labels
    )


    print(
        f"Built {output}"
    )



def run(filename):

    loader = BinaryReader(
        filename
    )


    program, labels = loader.load()


    cpu = CPU()


    cpu.load(
        program,
        labels
    )


    cpu.run()



def main():


    if len(sys.argv) < 2:

        print(
            """
QASMX

Usage:

 qasmx build file.qasmx
 qasmx run file.qxb
"""
        )

        return



    command = sys.argv[1]



    if command == "build":


        if len(sys.argv) < 3:

            print(
                "Missing source file"
            )

            return


        source=sys.argv[2]


        output = (
            source
            .replace(
                ".qasmx",
                ".qxb"
            )
        )


        build(
            source,
            output
        )



    elif command == "run":


        if len(sys.argv) < 3:

            print(
                "Missing qxb file"
            )

            return


        run(
            sys.argv[2]
        )



    else:

        print(
            "Unknown command:",
            command
        )



if __name__ == "__main__":

    main()