# https://projecteuler.net/problem=7

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer, prime_sieve

@timer
def main():
    n = 10_001
    sieve = prime_sieve(int(1e6)) # generate a arbitrarily large list of primes
    print(sieve[n])

if __name__ == "__main__":
    main()

# Answer: 104759