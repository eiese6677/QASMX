import struct

from vm.instruction import Instruction, Opcode
from vm.operand import Operand, OperandType


MAGIC = b"QASM"


class BinaryReader:


    def __init__(self, filename):

        with open(filename, "rb") as f:

            self.data = f.read()


        self.pos = 0



    def read_byte(self):

        value = self.data[self.pos]

        self.pos += 1

        return value



    def read_int(self):

        value = struct.unpack(
            "<i",
            self.data[self.pos:self.pos+4]
        )[0]


        self.pos += 4

        return value



    def read_string(self):

        length = self.read_byte()


        value = self.data[
            self.pos:self.pos+length
        ].decode()


        self.pos += length


        return value

    def read_operand(self):

        type_id = self.read_byte()


        operand_type = OperandType(
            type_id
        )


        if operand_type == OperandType.REGISTER:

            index = self.read_byte()

            value = f"R{index}"



        elif operand_type == OperandType.IMMEDIATE:

            value = str(
                self.read_int()
            )



        elif operand_type == OperandType.LABEL:

            value = self.read_string()



        elif operand_type == OperandType.QUBIT:

            value = self.read_string()



        return Operand(value)
    
    def read_instruction(self):

        opcode = Opcode(
            self.read_byte()
        )


        count = self.read_byte()


        args=[]


        for _ in range(count):

            args.append(
                self.read_operand()
            )


        return Instruction(
            opcode,
            args
        )
        
    def load(self):

        if self.data[:4] != MAGIC:
            raise Exception("Invalid QXB")

        self.pos = 5

        labels={}

        count=self.read_byte()

        for _ in range(count):

            name=self.read_string()
            pos=self.read_int()
            labels[name]=pos

        program=[]

        while self.pos < len(self.data):

            program.append(
                self.read_instruction()
            )


        return program, labels