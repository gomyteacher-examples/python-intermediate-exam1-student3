"""
Exercise 2: Advanced Iterators and Generators
Implementation of custom iterator class and generator functions.
"""

import functools
from typing import Iterator, Any, Callable


class PrimeGenerator:
    """
    Custom iterator class that generates prime numbers up to a given limit.
    """
    
    def __init__(self, limit: int):
        """
        Initialize the prime generator.
        
        Args:
            limit (int): Upper limit for prime number generation
        """
        self.limit = limit
        self.current = 2  # Start from first prime number
        self.primes_found = []
    
    def __iter__(self):
        """Return the iterator object."""
        return self
    
    def __next__(self) -> int:
        """
        Generate the next prime number.
        
        Returns:
            int: Next prime number
            
        Raises:
            StopIteration: When all primes up to limit have been generated
        """
        while self.current <= self.limit:
            if self._is_prime(self.current):
                prime = self.current
                self.primes_found.append(prime)
                self.current += 1
                return prime
            self.current += 1
        
        raise StopIteration
    
    def _is_prime(self, n: int) -> bool:
        """
        Check if a number is prime.
        
        Args:
            n (int): Number to check
            
        Returns:
            bool: True if prime, False otherwise
        """
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        
        # Check odd divisors up to sqrt(n)
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True
    
    def reset(self):
        """Reset the iterator to start from the beginning."""
        self.current = 2
        self.primes_found = []


def fibonacci_primes(n: int) -> Iterator[int]:
    """
    Generator function that yields the first n numbers that are both 
    Fibonacci numbers and prime numbers.
    
    Args:
        n (int): Number of fibonacci primes to generate
        
    Yields:
        int: Fibonacci numbers that are also prime
    """
    def is_prime(num: int) -> bool:
        """Helper function to check if a number is prime."""
        if num < 2:
            return False
        if num == 2:
            return True
        if num % 2 == 0:
            return False
        for i in range(3, int(num**0.5) + 1, 2):
            if num % i == 0:
                return False
        return True
    
    count = 0
    a, b = 0, 1
    
    while count < n:
        # Generate next Fibonacci number
        fib = a + b
        a, b = b, fib
        
        # Check if it's prime
        if is_prime(fib):
            yield fib
            count += 1


def memoize(func: Callable) -> Callable:
    """
    Decorator that caches function results to optimize recursive functions.
    
    Args:
        func (Callable): Function to memoize
        
    Returns:
        Callable: Memoized version of the function
    """
    cache = {}
    
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Create a hashable key from arguments
        key = str(args) + str(sorted(kwargs.items()))
        
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]
    
    # Add cache info method for debugging
    wrapper.cache = cache
    wrapper.cache_info = lambda: f"Cache size: {len(cache)}"
    return wrapper


@memoize
def fibonacci_recursive(n: int) -> int:
    """
    Recursive Fibonacci function optimized with memoization.
    
    Args:
        n (int): Position in Fibonacci sequence
        
    Returns:
        int: Fibonacci number at position n
    """
    if n <= 1:
        return n
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


# Demonstration and testing
if __name__ == "__main__":
    # Test PrimeGenerator
    print("=== Testing PrimeGenerator ===")
    prime_gen = PrimeGenerator(30)
    
    print("Primes up to 30:")
    primes = list(prime_gen)
    print(primes)
    
    # Test reset functionality
    prime_gen.reset()
    print("After reset, first 5 primes:")
    count = 0
    for prime in prime_gen:
        print(prime, end=" ")
        count += 1
        if count >= 5:
            break
    print()
    
    # Test with itertools (bonus feature)
    from itertools import islice, takewhile
    prime_gen.reset()
    print("First 3 primes using islice:", list(islice(prime_gen, 3)))
    
    prime_gen.reset()
    print("Primes less than 15 using takewhile:", 
          list(takewhile(lambda x: x < 15, prime_gen)))
    
    print("\n=== Testing fibonacci_primes ===")
    print("First 8 Fibonacci primes:")
    fib_primes = list(fibonacci_primes(8))
    print(fib_primes)
    
    print("\n=== Testing memoized Fibonacci ===")
    print("Computing fibonacci_recursive(35)...")
    result = fibonacci_recursive(35)
    print(f"Result: {result}")
    print(fibonacci_recursive.cache_info())
    
    # Test cache effectiveness
    print("Computing fibonacci_recursive(30) again (should be fast)...")
    result2 = fibonacci_recursive(30)
    print(f"Result: {result2}")
    print(fibonacci_recursive.cache_info())
