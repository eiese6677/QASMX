class Memory:

    def __init__(self, size=1024):

        self.mem = [0] * size

    def read(self, address):

        return self.mem[address]

    def write(self, address, value):

        self.mem[address] = value
