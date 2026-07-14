from assembler.binary import BinaryWriter



def compile(program, filename, labels):

    writer=BinaryWriter()

    for inst in program:

        writer.write_instruction(
            inst
        )

    writer.save(
        filename,
        labels
    )