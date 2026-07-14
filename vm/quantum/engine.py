from qiskit import QuantumCircuit
from qiskit_aer import Aer
from vm.operand import OperandType

from .gates import GATES


class QuantumEngine:

    def __init__(self):

        self.circuit = None

        self.qubits = 0

    def execute(self, inst):

        gate = GATES[inst.opcode]

        method = getattr(self.circuit, gate.qiskit_name)

        qubits = []

        params = []

        for operand in inst.args:

            if operand.type == OperandType.QUBIT:

                qubits.append(self.resolve_qubit(operand.value))

            else:

                params.append(self.resolve_parameter(operand))

        method(*params, *qubits)

    def resolve_qubit(self, text):

        # q[0]
        name, index = text[:-1].split("[")

        index = int(index)

        return index

    def allocate(self, count):

        self.qubits = count

        self.circuit = QuantumCircuit(count)

    def measure_all(self):

        self.circuit.measure_all()

    def resolve_parameter(self, operand):

        if operand.type == OperandType.IMMEDIATE:

            return float(operand.value)

        raise Exception(f"Unsupported parameter: {operand}")

    def run(self):

        backend = Aer.get_backend("aer_simulator")

        result = backend.run(self.circuit).result()

        return result.get_counts()
