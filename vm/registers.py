class Registers:

    def __init__(self):

        self.reg = {
            # General purpose
            "R0": 0,
            "R1": 0,
            "R2": 0,
            "R3": 0,
            # Special registers
            "SP": 0,  # Stack Pointer
            "BP": 0,  # Base Pointer
            "PC": 0,  # Program Counter
        }

    def read(self, name):

        return self.reg[name]

    def write(self, name, value):

        self.reg[name] = value

    def dump(self):

        print(self.reg)
