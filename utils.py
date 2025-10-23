#Collection of reusable utility functions

from time import monotonic_ns
def timer(func):
    """Decorator to time the execution of a function"""
    def wrap(*args, **kwargs):
        start = monotonic_ns()
        result = func(*args, **kwargs)
        end = monotonic_ns()
        print(func.__name__, f"|{(end - start) / 1_000_000_000 : .3f}")
        return result
    return wrap

import numpy as np
def prime_sieve(n):
    """Generate all prime numbers up to n using the Sieve of Eratosthenes"""
    sieve = np.ones(n + 1, dtype=bool)
    sieve[:: 2] = False
    for i in range(3, int(n ** .5) + 1, 2):
        if sieve[i]: sieve[i * i :: 2 * i] = False
    return np.r_[2, np.nonzero(sieve)[0][1:]]