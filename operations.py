class Operations:
    def __init__(self, num1=0, num2=0,operand = ""):
        self.num1 = num1
        self.num2 = num2
        self.operand = operand
        
    
   
    
    def addition(self, num1,num2):
        
        self.answer = int(num1) + int(num2)
        
        return self.answer
    
    def subtraction(self, num1,num2):

        self.answer = int(num1) - int(num2)
        return self.answer
    
    def multiplication(self, num1,num2):
        self.answer = int(num1) * int(num2)
        
        return self.answer
    
    def division(self, num1,num2):
        self.answer = int(num1) / int(num2)
        
        return self.answer
    
    @property
    def calculatioDeisplay(self):
        return f"The {self.operand} of number {self.num1} and num2 {self.num2} is {self.answer}"