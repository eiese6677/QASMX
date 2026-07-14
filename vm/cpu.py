from vm.instruction import Opcode
from vm.registers import Registers
from vm.memory import Memory
from vm.quantum.engine import QuantumEngine
from vm.quantum.gates import QUANTUM_OPCODES
from vm.stack import Stack


class CPU:

    def __init__(self):

        self.registers = Registers()

        self.memory = Memory()

        self.quantum = QuantumEngine()

        self.stack = Stack()

        self.program = []

        self.labels = {}

        self.pc = 0

        self.flag = False

    def load(self, program, labels):

        self.program = program

        self.labels = labels

    def step(self):

        inst = self.program[self.pc]
        op = inst.opcode

        print(f"[{self.pc}]", op.name, *[x.value for x in inst.args])

        if op in QUANTUM_OPCODES:
            self.quantum.execute(inst)
            self.pc += 1
            return

        # -----------------
        # Classical
        # -----------------

        if op == Opcode.MOV:

            dest = inst.args[0].value

            value = inst.args[1].resolve(self)

            self.registers.write(dest, value)

        elif op == Opcode.ADD:

            dest = inst.args[0].value

            value = inst.args[1].resolve(self)

            result = self.registers.read(dest) + value

            self.registers.write(dest, result)

        elif op == Opcode.SUB:

            dest = inst.args[0].value

            value = inst.args[1].resolve(self)

            result = self.registers.read(dest) - value

            self.registers.write(dest, result)

        # -----------------
        # Memory
        # -----------------

        elif op == Opcode.STORE:

            addr = inst.args[0].resolve(self)

            value = inst.args[1].resolve(self)

            self.memory.write(addr, value)

        elif op == Opcode.LOAD:

            reg_name = inst.args[0].value

            addr = inst.args[1].resolve(self)

            self.registers.write(reg_name, self.memory.read(addr))

        # -----------------
        # Quantum
        # -----------------

        elif op == Opcode.QALLOC:

            name = inst.args[0].value
            size = inst.args[1].resolve(self)

            self.quantum.allocate(name, size)

        elif op == Opcode.QRUN:

            result = self.quantum.run()

            print("Quantum Result:", result)

        elif op == Opcode.MEASURE:

            qubit = inst.args[0].value
            register = inst.args[1].value

            value = self.quantum.measure(qubit)

            self.registers.write(register, value)

            print(f"MEASURE {qubit} -> {register} = {value}")

        elif op == Opcode.HALT:

            self.running = False

            return

        elif op == Opcode.CMP:

            a = inst.args[0].resolve(self)

            b = inst.args[1].resolve(self)

            self.flag = a == b

        elif op == Opcode.JMP:

            label = inst.args[0].value
            self.pc = self.labels[label]

            return

        elif op == Opcode.JE:

            label = inst.args[0].value

            if self.flag:

                self.pc = self.labels[label]

                return

        elif op == Opcode.CALL:

            label = inst.args[0].value

            # 다음 명령 주소 저장
            self.stack.push(self.pc + 1)

            self.pc = self.labels[label]

            return

        elif op == Opcode.RET:

            address = self.stack.pop()
            self.pc = address

            return

        elif op == Opcode.PUSH:

            value = inst.args[0].resolve(self)

            self.stack.push(value)

        elif op == Opcode.POP:

            reg = inst.args[0].value
            value = self.stack.pop()

            self.registers.write(reg, value)

        elif op == Opcode.ENTER:

            size = inst.args[0].resolve(self)

            # 이전 BP 저장
            self.stack.push(self.registers.read("BP"))

            # 현재 SP 저장
            self.registers.write("BP", self.stack.size())

            # local variable 공간 생성
            for _ in range(size):

                self.stack.push(0)

        elif op == Opcode.LEAVE:

            bp = self.registers.read("BP")

            while self.stack.size() > bp:

                self.stack.pop()

            old_bp = self.stack.pop()

            self.registers.write("BP", old_bp)

        self.pc += 1

    def run(self):

        self.running = True

        while self.running and self.pc < len(self.program):

            self.step()
