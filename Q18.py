def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

print(7, "is prime:", is_prime(7))
print(10, "is prime:", is_prime(10))