num = int(input("Enter the number of fibonacci iterations you want to display = "))
n1 = 0
n2 = 1
sum = 1
i = 0
while i < num:
    print(f"{n1} + {n2} = {sum}")
    n1 = n2
    n2 = sum
    sum = n1 + n2
    i += 1