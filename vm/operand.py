from enum import Enum


class OperandType(Enum):

    REGISTER = 1
    IMMEDIATE = 2
    LABEL = 3
    QUBIT = 4



class Operand:


    def __init__(self, value):

        self.value = value

        self.type = self.detect(value)



    def detect(self, value):

        if value.startswith("R"):

            return OperandType.REGISTER


        if value.startswith("q["):

            return OperandType.QUBIT


        if value.lstrip("-").isdigit():

            return OperandType.IMMEDIATE


        return OperandType.LABEL



    def resolve(self, cpu):

        if self.type == OperandType.REGISTER:

            return cpu.registers.read(
                self.value
            )


        elif self.type == OperandType.IMMEDIATE:

            return int(
                self.value
            )


        elif self.type == OperandType.LABEL:

            return cpu.labels[self.value]


        else:

            return self.value

    def write_operand(self,operand):

        self.write_byte(
            operand.type.value
        )

        if operand.type == OperandType.REGISTER:

            index=int(
                operand.value[1:]
            )

            self.write_byte(
                index
            )

        elif operand.type == OperandType.IMMEDIATE:

            self.write_int(
                int(operand.value)
            )

        elif operand.type == OperandType.LABEL:

            self.write_string(
                operand.value
            )

        elif operand.type == OperandType.QUBIT:

            self.write_string(
                operand.value
            )

    def __repr__(self):

        return (
            f"Operand("
            f"{self.type.name}, "
            f"{self.value})"
        )