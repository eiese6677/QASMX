from enum import IntEnum
from dataclasses import dataclass
from vm.operand import Operand

class Opcode(IntEnum):

    NOP = 0


    # Classical
    MOV = 1
    ADD = 2
    SUB = 3

    LOAD = 4
    STORE = 5


    # Flow
    JMP = 10
    CMP = 11
    JE = 12

    CALL = 13
    RET = 14

    PUSH = 15
    POP = 16

    ENTER = 17
    LEAVE = 18


    # Quantum
    QALLOC = 50
    H = 51
    X = 52
    CX = 53
    MEASURE = 54

    QRUN = 55


    # System
    HALT = 255

@dataclass
class Instruction:

    opcode: Opcode

    args: list[Operand]

    line: int = 0


    def __repr__(self):

        return (
            f"Instruction("
            f"{self.opcode.name}, "
            f"{self.args}, "
            f"line={self.line})"
        )
    
    def write_instruction(self,inst):

        # opcode
        self.write_byte(
            inst.opcode.value
        )

        # argument 개수
        self.write_byte(
            len(inst.args)
        )

        for arg in inst.args:

            self.write_operand(arg)