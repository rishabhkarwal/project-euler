# https://projecteuler.net/problem=5

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer

@timer
def main():
    """
    Number	Prime Factorisation
        1	1 
        2	2
        3	3
        4	2²
        5	5
        6	2 * 3
        7	7
        8	2³
        9	3²
        10	2 * 5
        11	11
        12	2² * 3
        13	13
        14	2 * 7
        15	3 * 5
        16	2⁴
        17	17
        18	2 * 3²
        19	19
        20	2² * 5

    And now you muliply the greatest power of each prime together:

        2⁴ * 3² * 5 * 7 * 11 * 13 * 17 * 19 = 232_792_560
    """
    print((2 ** 4) * (3 ** 2) * 5 * 7 * 11 * 13 * 17 * 19)

if __name__ == "__main__":
    main()

# Answer: 232792560