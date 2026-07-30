import math


def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = int(math.sqrt(n))
    print(limit)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True


def primes(n):
    result = []
    for i in n:
        if is_prime(i):
            result.append(i)
    return result


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 12, 15]
print(primes(nums))
