num = int(input("Enter a number = "))
print(f"The number entered is {num}")

if num > 0:
    print(f"{num} is a positive number")
elif num < 0:
    print(f"{num} is a negative number")
else:
    print(f"{num} is equal to zero")

if num % 2 == 0 and num % 5 == 0:
    print(f"{num} is divisible by both 2 and 5")
elif num % 2 == 0:
    print(f"{num} is divisible only by 2")
elif num % 5 == 0:
    print(f"{num} is divisible only by 5")
else:
    print(f"{num} is not divisble by both 2 and 5")