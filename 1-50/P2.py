# https://projecteuler.net/problem=2

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer

@timer
def main():
    a, b = 1, 2
    result = 0
    while a < 4_000_000:
        result += a * ((a & 1) ^ 1)
        # a & 1: returns True (1) if a is odd and False (0) if a is even
        # ^ 1: flips the bit
        a, b = b, a + b
    print(result)

if __name__ == "__main__":
    main()

# Answer: 4613732