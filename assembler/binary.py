import struct
from typing import Dict

from vm.operand import OperandType


MAGIC = b"QASM"


class BinaryWriter:
    def __init__(self) -> None:
        self.data = bytearray()

    def write_byte(self, value: int) -> None:
        self.data += struct.pack("B", value)

    def write_int(self, value: int) -> None:
        self.data += struct.pack("<i", value)

    def write_string(self, value: str) -> None:
        encoded = value.encode()
        length = len(encoded)
        if length >= 256:
            raise ValueError("String too long to encode")

        self.write_byte(length)
        self.data += encoded

    def write_instruction(self, inst) -> None:
        self.write_byte(inst.opcode.value)
        self.write_byte(len(inst.args))

        for arg in inst.args:
            self.write_operand(arg)

    def write_operand(self, operand) -> None:
        self.write_byte(operand.type.value)

        if operand.type == OperandType.REGISTER:
            # register names like R0, R1 -> numeric index
            self.write_byte(int(operand.value[1:]))

        elif operand.type == OperandType.IMMEDIATE:
            self.write_int(int(operand.value))

        elif operand.type in (OperandType.LABEL, OperandType.QUBIT):
            self.write_string(operand.value)

    def save(self, filename: str, labels: Dict[str, int]) -> None:
        with open(filename, "wb") as f:
            f.write(MAGIC)
            f.write(bytes([1]))

            # label count
            f.write(bytes([len(labels)]))

            for name, pos in labels.items():
                encoded = name.encode()
                self.write_byte(len(encoded))
                f.write(encoded)
                f.write(struct.pack("<i", pos))

            f.write(self.data)
