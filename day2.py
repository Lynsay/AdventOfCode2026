#!/usr/bin/python
'''
    Author: Lynsay A. Shepherd
    
    Date: 2nd December 2026
    
    Desc: Advent of Code, Day 2
'''

from collections import Counter
from math import prod


def dayTwo():
    #read in the input file
        with open('dayTwoInput.txt', 'r') as file:
            data = file.read()
            
            #find first r
            firstR=data.find("r")
            print(firstR)
            
            #count the difference in positions in the string
            print("this is a work in progress...")
            


def main():
    dayTwo()

if __name__ == '__main__':
    main()