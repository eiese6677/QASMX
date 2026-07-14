from vm.instruction import Opcode
from vm.registers import Registers
from vm.memory import Memory
from vm.quantum import QuantumEngine



class CPU:


    def __init__(self):

        self.registers = Registers()
        self.memory = Memory()
        self.quantum = QuantumEngine()


        self.program=[]
        self.labels = {}

        self.pc=0
        self.flag=False


    def load(self, program, labels):

        self.program=program

        self.labels=labels


    def step(self):

        inst=self.program[self.pc]


        op=inst.opcode


        print(
            f"[{self.pc}] {op.name} {inst.args}"
        )


        # -----------------
        # Classical
        # -----------------

        if op == Opcode.MOV:

            reg=inst.args[0]

            value=int(
                inst.args[1]
            )

            self.registers.write(
                reg,
                value
            )



        elif op == Opcode.ADD:

            reg=inst.args[0]

            value=int(
                inst.args[1]
            )

            old=self.registers.read(reg)


            self.registers.write(
                reg,
                old+value
            )



        elif op == Opcode.SUB:

            reg=inst.args[0]

            value=int(
                inst.args[1]
            )


            old=self.registers.read(reg)


            self.registers.write(
                reg,
                old-value
            )



        # -----------------
        # Memory
        # -----------------


        elif op == Opcode.STORE:

            addr=int(inst.args[0])

            reg=inst.args[1]


            self.memory.write(
                addr,
                self.registers.read(reg)
            )



        elif op == Opcode.LOAD:

            reg=inst.args[0]

            addr=int(inst.args[1])


            self.registers.write(
                reg,
                self.memory.read(addr)
            )



        # -----------------
        # Quantum
        # -----------------


        elif op == Opcode.QALLOC:

            name=inst.args[0]

            size=int(
                inst.args[1]
            )


            self.quantum.allocate(
                name,
                size
            )



        elif op == Opcode.H:

            self.quantum.h(
                inst.args[0]
            )



        elif op == Opcode.X:

            self.quantum.x(
                inst.args[0]
            )



        elif op == Opcode.CX:

            self.quantum.cx(
                inst.args[0],
                inst.args[1]
            )



        elif op == Opcode.RUN:

            result=self.quantum.run()

            print(result)

        elif op == Opcode.CMP:


            left=inst.args[0]

            right=inst.args[1]


            if left.startswith("R"):

                left_value=self.registers.read(
                    left
                )

            else:

                left_value=int(left)



            if right.startswith("R"):

                right_value=self.registers.read(
                    right
                )

            else:

                right_value=int(right)



            self.flag = (
                left_value == right_value
            )

        elif op == Opcode.JMP:


            label=inst.args[0]


            self.pc = self.labels[label]


            return

        elif op == Opcode.JE:


            label=inst.args[0]


            if self.flag:

                self.pc=self.labels[label]

                return

        self.pc+=1



    def run(self):

        while self.pc < len(self.program):

            self.step()