# -*- coding: utf-8 -*-
"""
Updated Jan 21, 2018
The primary goal of this file is to demonstrate a simple unittest implementation

@author: jrr
@author: rk
"""

import unittest

from Triangle import classifyTriangle

# This code implements the unit test functionality
# https://docs.python.org/3/library/unittest.html has a nice description of the framework

class TestTriangles(unittest.TestCase):
    # define multiple sets of tests as functions with names that begin
    # Valid cases
    def testRightTriangleA(self): 
        self.assertEqual(classifyTriangle(3,4,5),'Right','3,4,5 is a Right triangle')

    def testRightTriangleB(self): 
        self.assertEqual(classifyTriangle(5,3,4),'Right','5,3,4 is a Right triangle')
        
    def testEquilateralTriangles(self): 
        self.assertEqual(classifyTriangle(1,1,1),'Equilateral','1,1,1 should be equilateral')

    def testIsoscelesTriangles(self):
        self.assertEqual(classifyTriangle(2,2,3),'Isosceles','2,2,3 should be a Isosceles triangle')

    def testScaleneTriangles(self):
        self.assertEqual(classifyTriangle(4,5,6),'Scalene','4,5,6 should be a Scalene triangle')

    # Invalid cases
    def testInvalidTrianglesA(self):
        self.assertEqual(classifyTriangle(1,2,3),'NotATriangle','1,2,3 should be equilateral')

    def testInvalidTrianglesB(self):
        self.assertEqual(classifyTriangle(0,2,3),'InvalidInput','0,2,3 should be a Isosceles triangle')

    def testInvalidTrianglesC(self):
        self.assertEqual(classifyTriangle(-1,2,3),'InvalidInput','-1,2,3 should be a Scalene triangle')

    def testInvalidTrianglesD(self):
        self.assertEqual(classifyTriangle(300,200,200),'InvalidInput','300,200,200 should be a Scalene triangle')

    def testInvalidTrianglesE(self):
        self.assertEqual(classifyTriangle(0.3,0.4,0.5),'InvalidInput','0.3,0.4,0.5 should be a Scalene triangle')
if __name__ == '__main__':
    print('Running unit tests')
    unittest.main()

