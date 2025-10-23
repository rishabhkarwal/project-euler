# https://projecteuler.net/problem=9

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from utils import timer

@timer
def main():
    """
    You can write a Pythagorean triplet by using the formula
        a = 2mn, b = m² - n², c = m² + n²   where m > n | m, n ∈ Z 

    ∵ a + b + c = 1000
    ∴ 2mn + m² - n² + m² + n² = 1000
                    2mn + 2m² = 1000    n² cancel out on LHS
                     m(n + m) = 500     / 2 & factorise LHS

    ∵ n ≠ 0 ⇒ m + n > m ALSO ∵ m, n ∈ Z ⇒ m + n ∈ Z
    
    Factors of 500: (1, 500), (2, 250), (4, 125), (5, 100), (10, 50), (20, 25)
    ∵ b = m² - n² ∴ n² < m² as b is a positive integer by definition
        This means that the difference between the factors within a pair (this is n)
        must be less than the smallest factor (this is m)
    And so for each case:
                    m, n        n < m
        (1, 500)    1, 499      No
        (2, 250)    2, 248      No
        (4, 125)    4, 121      No
        (5, 100)    5, 95       No
        (10, 50)    10, 40      No
        (20, 25)    20, 5       Yes

    Meaning that (m, n) is (20, 5)

        ∴ a = 2 * 20 * 5, b = 20² - 5², c = 20² + 5²
          a = 200, b = 375, c = 425 
          
                            □
    """
    print(200 * 375 * 425)

if __name__ == "__main__":
    main()

# Answer: 31875000