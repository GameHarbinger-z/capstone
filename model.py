import string

class Model():
    def __init__(self, input):
        self.input = input
    
    def capitalize(self):
        output = str(self.input).upper()
        return output
    
    def invert(self):
        input = str(self.input)
        output = input[::-1]
        return output
    
    def clear(self):
        self.input = ""
        return self.input