num = int(input("Enter the number of iterations of the fibonacci series you want = "))
n1 = 0
n2 = 1
sum = n1 + n2
for i in range(0 , num):
    print(f"{n1} + {n2} = {sum}")
    n1 = n2
    n2 = sum
    sum = n1 + n2
