def is_prime(n):  # for specific number
    if n < 2:
        return False
    i = 2
    while i < n:
        if n % i == 0:
            return False
        i += 1
    return True


def primes_up_to(limit):  # for range of numbers
    num = 2
    while num <= limit:
        if is_prime(num):
            print(num, end=" ")
        num += 1


primes_up_to(30)
print()
print(is_prime(30))
