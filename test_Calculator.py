import unittest

from calculator import Calculate


class testCalculator(unittest.TestCase):
    def testAddition(self):
        self.assertEqual(Calculate.calculate(2,3),5)
        
    def testSubtraction(self):
        self.assertEqual(Calculate.calculate(5,2),3)
        
    def testMultiplication(self):
        self.assertEqual(Calculate.calculate(2,3),6)
        
    def testDivision(self):
        self.assertEqual(Calculate.calculate(6,3),2)
    
if __name__ == "__main__":
    unittest.main()