class Stack:


    def __init__(self):

        self.data=[]



    def push(self,value):

        self.data.append(value)



    def pop(self):

        if len(self.data)==0:

            raise Exception(
                "Stack empty"
            )

        return self.data.pop()



    def size(self):

        return len(self.data)