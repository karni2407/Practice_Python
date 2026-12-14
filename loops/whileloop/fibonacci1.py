num = int(input("Enter the number till which you want the fibonacci series to be displayed = "))
n1 = 0
n2 = 1
sum = n1 + n2
while sum < num:
    print(f"{n1} + {n2} = {sum}")
    n1 = n2
    n2 = sum
    sum = n1 + n2
