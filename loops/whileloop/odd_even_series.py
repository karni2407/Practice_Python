num = int(input("Enter the point till which the numbers are to be displayed = "))
i = 1
e = 0
o = 0

while i <= num:
    if i % 2 == 0:
        print(f"{i} is an even number")
        e += 1
    else:
        print(f"{i} is an odd number")
        o += 1
    i += 1

print(f"There are {e} even numbers")
print(f"There are {o} odd numbers")
