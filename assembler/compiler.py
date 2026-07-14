from typing import List, Dict, Any

from assembler.binary import BinaryWriter


def compile(program: List[Any], filename: str, labels: Dict[str, int]) -> None:
    """Write the assembled `program` to `filename` using provided `labels`."""

    writer = BinaryWriter()

    for inst in program:
        writer.write_instruction(inst)

    writer.save(filename, labels)
