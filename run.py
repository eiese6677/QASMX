from vm.cpu import CPU
from vm.loader import BinaryReader

loader = BinaryReader(
    "program.qxb"
)

cpu = CPU()

program, labels = loader.load()

cpu.load(
    program,
    labels
)

cpu.run()
