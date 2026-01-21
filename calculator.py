import sys
from operations import Operations

calc = Operations()
##Creating a new class
class Calculate:
    def __init__(self):
        pass
    
   #Main funtion that runs the simulations of the calculator 
    def calculate():
        print("Welcome to the Calcalator")
        num1 = input("Please input the First Number: ")
        num2 = input("Please input the Second Number: ")
        operant = input("Please input the Operant (+,-,/): ")
        calc.num1 = int(num1)
        calc.num2 = int(num2)
        calc.operand = operant
   
   #conditions based on what needs to be calculated   
        if '+' == operant or 'add' in operant.lower():
            calc.addition(num1,num2)
            print(calc.calculatioDeisplay)
        elif '-' == operant or 'subtract' in operant.lower():
            calc.subtraction(num1,num2)
            print(calc.calculatioDeisplay)
        elif '/' == operant or 'divide' in operant.lower():
            calc.division(num1,num2)
            print(calc.calculatioDeisplay)
        elif '*' == operant or 'multiply' in operant.lower():
            calc.multiplication(num1,num2)
            print(calc.calculatioDeisplay)
        elif operant.lower().startswith('cos') or operant.lower().startswith('sin') or operant.lower().startswith('tan'):
            calc.angles(int(num1),int(num2),operant)
            
#run the methods and classes for the OOP
print(Calculate.calculate())

    
    




