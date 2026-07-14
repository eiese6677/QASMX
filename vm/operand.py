from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any


class OperandType(Enum):

    REGISTER = 1
    IMMEDIATE = 2
    LABEL = 3
    QUBIT = 4


REGISTERS = frozenset({"R0", "R1", "R2", "R3", "SP", "BP", "IP"})


@dataclass
class Operand:
    value: Any
    type: OperandType | None = None

    def __post_init__(self) -> None:
        if self.type is None:
            self.type = self.detect(self.value)

    def detect(self, value: Any) -> OperandType:
        if isinstance(value, str):
            if value in REGISTERS:
                return OperandType.REGISTER

            if value.startswith("q["):
                return OperandType.QUBIT

            if value.lstrip("-").isdigit():
                return OperandType.IMMEDIATE

        return OperandType.LABEL

    def resolve(self, cpu: Any) -> Any:
        if self.type == OperandType.REGISTER:
            return cpu.registers.read(self.value)

        if self.type == OperandType.IMMEDIATE:
            return int(self.value)

        # LABEL and QUBIT return their raw representation
        return self.value

    def __repr__(self) -> str:  # pragma: no cover - simple repr
        return f"Operand({self.type.name}, {self.value})"
