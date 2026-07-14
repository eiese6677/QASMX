from typing import List, Dict, Any

from vm.instruction import Opcode, Instruction
from vm.operand import Operand


class Parser:
    def __init__(self) -> None:
        self.labels: Dict[str, int] = {}

    def parse(self, tokens: List[Dict[str, Any]]) -> List[Instruction]:
        """Parse token list into Instructions and record label positions."""

        # First pass: compute label -> instruction index
        instr_index = 0
        for item in tokens:
            parts = item["tokens"]
            if not parts:
                continue

            if parts[0].endswith(":"):
                self.labels[parts[0][:-1]] = instr_index
            else:
                instr_index += 1

        # Second pass: build instructions
        program: List[Instruction] = []

        for item in tokens:
            parts = item["tokens"]
            if not parts:
                continue

            if parts[0].endswith(":"):
                continue

            try:
                opcode = Opcode[parts[0]]
            except KeyError as exc:
                raise ValueError(f"Unknown opcode: {parts[0]}") from exc

            args = [Operand(x) for x in parts[1:]]

            program.append(Instruction(opcode, args, item["line"]))

        return program
