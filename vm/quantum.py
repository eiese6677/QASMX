from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator



class QuantumEngine:


    def __init__(self):

        self.registers={}
        self.total=0
        self.circuit=None



    def allocate(self,name,size):

        self.registers[name]=list(
            range(
                self.total,
                self.total+size
            )
        )

        self.total+=size


        self.circuit=QuantumCircuit(
            self.total
        )



    def resolve(self,target):

        name=target.split("[")[0]

        index=int(
            target.split("[")[1]
            .replace("]","")
        )

        return self.registers[name][index]



    def h(self,target):

        self.circuit.h(
            self.resolve(target)
        )


    def x(self,target):

        self.circuit.x(
            self.resolve(target)
        )


    def cx(self,a,b):

        self.circuit.cx(
            self.resolve(a),
            self.resolve(b)
        )

    def measure(self, target):

        self.circuit.measure_all()


        result = AerSimulator().run(
            self.circuit,
            shots=1
        ).result()


        counts = result.get_counts()


        value = list(
            counts.keys()
        )[0]


        # 문자열 비트 변환
        return int(value[-1])

    def run(self):

        if self.circuit is None:

            print(
                "No quantum circuit."
            )

            return {}


        self.circuit.measure_all()


        result = AerSimulator().run(
            self.circuit,
            shots=1024
        ).result()


        return result.get_counts()