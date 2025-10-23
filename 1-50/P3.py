# https://projecteuler.net/problem=3

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer, prime_sieve

@timer
def main():
    n = 600_851_475_143
    sieve = prime_sieve(int(n ** .5 + 1)) # generate a list of all primes until root(n)
    largest = 1
    for number in sieve:
        if not(n % number): largest = number # if number is a multiple of n; n % number = 0; using not() will make it True in that case
    print(largest)

if __name__ == "__main__":
    main()

# Answer: 6857