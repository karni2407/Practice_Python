num = int(input("Enter the number till which the series should go = "))
n1 = 0
n2 = 1
temp = 0

while n2 < num:
    temp = n1 + n2
    print(f"{n1} + {n2} = {temp}")
    n1 = n2
    n2 = temp










