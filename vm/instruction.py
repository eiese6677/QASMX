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

    # Single qubit gates
    H = 51
    X = 52
    Y = 53
    Z = 54

    S = 55
    T = 56

    # Multi qubit gates
    CX = 60
    CZ = 61
    SWAP = 62
    CCX = 63

    # Rotation gates
    RX = 70
    RY = 71
    RZ = 72

    MEASURE = 80

    QRUN = 90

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
