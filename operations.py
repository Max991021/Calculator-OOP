class Operations:
    def __init__(self, num1=0, num2=0,operand = ""):
        self.num1 = num1
        self.num2 = num2
        self.operand = operand
        
    
   
    
    def addition(self):
        
        self.add = self.num1 + self.num2
        
        return self.add
    
    def subtraction(self):

        self.subtract = self.num1 - self.num2
        return self.subtract
    
    def multiplication(self):
        self.multiply = self.num1 * self.num2
        
        return self.multiply
    
    def division(self):
        self.divide = self.num1 / self.num2
        
        return self.divide
    
    @property
    def calculatioDeisplay(self):
        return f"The {self.operand} of number {self.num1} and num2 {self.num2} is {self.add}"