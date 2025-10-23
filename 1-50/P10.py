# https://projecteuler.net/problem=10

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer, prime_sieve

@timer
def main():
    n = 2_000_000
    print(sum(prime_sieve(n)))

if __name__ == "__main__":
    main()

# Answer: 142913828922