# https://projecteuler.net/problem=6

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer

def sum_of_the_squares(n):
    return sum(i * i for i in range(n + 1))

def square_of_the_sum(n):
    sum = n * (n + 1) / 2
    return sum * sum

@timer
def main():
    n = 100
    print(int(abs(sum_of_the_squares(n) - square_of_the_sum(n))))

if __name__ == "__main__":
    main()

# Answer: 25164150