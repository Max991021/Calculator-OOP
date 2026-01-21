import math

class Operations:
    #initilaize my constructor with everything needed 
    def __init__(self, num1=0, num2=0,operand = ""):
        self.num1 = num1
        self.num2 = num2
        self.operand = operand
        
    
   #funtions for different operations
    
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
    
    def angles(self, num1,num2,operand):
        if operand.lower().startswith('cos'):
            self.answer = num1*math.cos(math.radians(num2))
        elif operand.lower().startswith('sin'):
            self.answer = num1*math.sin(math.radians(num2))
        elif operand.lower().startswith('tan'):
            self.answer = num1*math.tan(math.radians(num2))
        
        print(f"The {num1}*{operand}({num2})is {self.answer}")
        return self.answer
   
   #getter method for the display 
    @property
    def calculatioDeisplay(self):
        return f"The {self.operand} of number {self.num1} and num2 {self.num2} is {self.answer}"