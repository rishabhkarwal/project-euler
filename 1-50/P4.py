# https://projecteuler.net/problem=4

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer

def is_palindrome(n):
    s = str(n)
    return s == s[::-1]

@timer
def main():
    largest = -1
    for a in range(999, 0, -1):
        for b in range(a, 0, -1):
            product = a * b
            if is_palindrome(product): largest = max(product, largest)
    print(largest)
            
if __name__ == "__main__":
    main()

# Answer: 906609