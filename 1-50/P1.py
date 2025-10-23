# https://projecteuler.net/problem=1

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer

@timer
def main():
    print(sum(n for n in range(1_000) if not(n % 3 and n % 5)))

if __name__ == "__main__":
    main()
    
# Answer: 233168