#!/usr/bin/python
'''
    Author: Lynsay A. Shepherd
    
    Date: 1st December 2026
    
    Desc: Advent of Code, Day 1
'''

from collections import Counter
from math import prod


def dayOne():
    #read in the input file
    with open('input.txt', 'r') as file:
        data = file.read().splitlines()
        
        #find the most common things
        countResults = Counter(data)
        
        #highest values
        topThree = countResults.most_common(3)
        
        #Take the top three things, multiply
        topValues = [int(v) for v, _ in topThree]
        
        #top three
        print(topValues)
        print(prod(topValues))
        
        #bottom three
        bottomThree = countResults.most_common()[:-4:-1]
        bottomValues = [int(v) for v, _ in bottomThree]
        #bottom three
        print(bottomValues)
        print(prod(bottomValues))

def main():
    dayOne()

if __name__ == '__main__':
    main()