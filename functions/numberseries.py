def table(n):
    i = 1
    print(f"------Table of {n}------")
    for i in range(1,11):
        print(f"{n} x {i} = {n*i}")
    return ""
    

num = int(input("Enter a number = "))
print(table(num))
