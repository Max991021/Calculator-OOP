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
    
    def subtraction(self, subtract):
        self.subtract = subtract
        subtract = self.num1 - self.num2
        
        return subtract
    
    def multiplication(self, multiply):
        self.multiply = multiply
        multiply = self.num1 * self.num2
        
        return multiply
    
    def division(self, divide):
        self.divide = divide
        divide = self.num1 / self.num2
        
        return divide
    