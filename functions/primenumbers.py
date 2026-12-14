def is_prime(b):
    if b < 2 :
        return f"{b} is not a prime number!" #False can be used as well
    i = 2
    for i in range(2,b):
        if b % i == 0:
            return f"{b} is not a prime number!" #False can be used as well
            break
    return f"{b} is a prime number!" #True can be used as well

def prime_series(l):
    if l <= 2:
        print(f"Choose a limit greater than 2!")
        return None
    else:
        for i in range(2,l + 1):
            for j in range(2,i):
                if i % j == 0:
                    break
            else:
                print(i, end=" ")


num = int(input("Enter a number = "))
limit = int(input("Enter the limit till which you would want prime numbers to be printed = "))
print(is_prime(num))
print(prime_series(limit))
