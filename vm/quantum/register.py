from dataclasses import dataclass


@dataclass
class QuantumRegisterInfo:

    name: str
    size: int
    offset: int
