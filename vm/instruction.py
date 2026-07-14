from enum import IntEnum
from dataclasses import dataclass


class Opcode(IntEnum):

    NOP = 0

    MOV = 1
    ADD = 2
    SUB = 3

    LOAD = 4
    STORE = 5


    JMP = 10
    CMP = 11
    JE = 12
    CALL = 13
    RET = 14


    QALLOC = 50
    H = 51
    X = 52
    CX = 53
    MEASURE = 54

    RUN = 255



@dataclass
class Instruction:

    opcode: Opcode

    args: list[str]

    line: int = 0


    def __repr__(self):

        return (
            f"Instruction("
            f"{self.opcode.name}, "
            f"{self.args}, "
            f"line={self.line})"
        )