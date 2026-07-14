from dataclasses import dataclass
from vm.instruction import Opcode


@dataclass(frozen=True)
class Gate:
    qiskit_name: str
    qubits: int
    params: int = 0


GATES = {
    Opcode.H: Gate("h", 1),
    Opcode.X: Gate("x", 1),
    Opcode.Y: Gate("y", 1),
    Opcode.Z: Gate("z", 1),
    Opcode.S: Gate("s", 1),
    Opcode.T: Gate("t", 1),
    Opcode.CX: Gate("cx", 2),
    Opcode.CZ: Gate("cz", 2),
    Opcode.SWAP: Gate("swap", 2),
    Opcode.CCX: Gate("ccx", 3),
    Opcode.RX: Gate("rx", 1, 1),
    Opcode.RY: Gate("ry", 1, 1),
    Opcode.RZ: Gate("rz", 1, 1),
}

QUANTUM_OPCODES = frozenset(GATES.keys())