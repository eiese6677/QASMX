import struct

from vm.operand import OperandType


MAGIC = b"QASM"


class BinaryWriter:


    def __init__(self):

        self.data = bytearray()



    def write_byte(self,value):

        self.data += struct.pack(
            "B",
            value
        )



    def write_int(self,value):

        self.data += struct.pack(
            "<i",
            value
        )



    def write_string(self,value):

        encoded=value.encode()

        self.write_byte(
            len(encoded)
        )

        self.data += encoded



    def write_instruction(self,inst):

        self.write_byte(
            inst.opcode.value
        )


        self.write_byte(
            len(inst.args)
        )


        for arg in inst.args:

            self.write_operand(arg)



    def write_operand(self,operand):

        self.write_byte(
            operand.type.value
        )


        if operand.type == OperandType.REGISTER:

            self.write_byte(
                int(operand.value[1:])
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

    def save(self, filename, labels):

        with open(filename,"wb") as f:

            f.write(MAGIC)

            f.write(bytes([1]))


            # label count

            f.write(
                bytes([len(labels)])
            )


            for name,pos in labels.items():

                encoded=name.encode()

                f.write(
                    bytes([len(encoded)])
                )

                f.write(encoded)


                f.write(
                    struct.pack(
                        "<i",
                        pos
                    )
                )


            f.write(self.data)