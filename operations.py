class Calculations:
    def __init__(self, num1, num2, operand):
        self.num1 = num1
        self.num2 = num2
        self.operand = operand
        
    
    @property
    def calculatioDeisplay(self):
        return f"The {self.operand} of number {self.num1} and num2 is {self.add}"
    
    def addition(self, add):
        self.add = add
        add = self.num1 + self.num2
        
        return add