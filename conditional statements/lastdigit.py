num = int(input("Enter a number = "))
lastdigit = 0
if num % 10 == 0:
    print(f"The last digit of {num} is {lastdigit}")
else:
    lastdigit = num % 10
    print(f"The last digit of {num} is {lastdigit}")

