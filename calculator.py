import sys
from operations import Operations

calc = Operations()

class Calculate:
    def __init__(self):
        pass
    
    
    def calculate():
        print("Welcome to the Calcalator")
        num1 = input("Please input the First Number: ")
        num2 = input("Please input the Second Number: ")
        operant = input("Please input the Operant (+,-,/): ")
        calc.num1 = int(num1)
        calc.num2 = int(num2)
        calc.operand = operant
        
        if '+' == operant or 'add' in operant.lower():
            calc.addition()
        elif '-' == operant or 'subtract' in operant.lower():
            calc.subtraction()
        elif '/' == operant or 'divide' in operant.lower():
            calc.division()
        elif '*' == operant or 'multiply' in operant.lower():
            calc.multiplication()
            
            
print(Calculate.calculate())
print(calc.calculatioDeisplay)
    
    




