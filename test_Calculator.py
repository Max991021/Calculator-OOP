import unittest

from calculator import Calculate
from operations import Operations

#Goood Test cases that are working
class testCalculator(unittest.TestCase):
    def testAddition(self):
        self.assertEqual(Operations.addition(self,2,3),5)
        
    def testSubtraction(self):
        self.assertEqual(Operations.subtraction(self,5,2),3)
        
    def testMultiplication(self):
        self.assertEqual(Operations.multiplication(self,2,3),6)
        
    def testDivision(self):
        self.assertEqual(Operations.division(self,6,3),2)
    
    def testAngles(self):
        self.assertEqual(Operations.angles(self,10,90,'sin'),10)
if __name__ == "__main__":
    unittest.main()