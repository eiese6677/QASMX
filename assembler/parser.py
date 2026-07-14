from vm.instruction import (
    Opcode,
    Instruction
)



class Parser:


    def __init__(self):

        self.labels={}

    def parse(self, tokens):

        program = []

        # 1차: label 위치 계산
        for item in tokens:

            parts = item["tokens"]

            if parts[0].endswith(":"):
                self.labels[parts[0][:-1]] = len(program)
            else:
                program.append(None)


        # 2차: instruction 생성
        program = []

        for item in tokens:

            parts = item["tokens"]

            if parts[0].endswith(":"):
                continue

            program.append(
                Instruction(
                    Opcode[parts[0]],
                    parts[1:],
                    item["line"]
                )
            )

        return program