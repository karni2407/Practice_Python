num = int(input("Enter a number = "))
fact = 1
i = 0

for i in range(1 , num + 1):
    fact = fact * i 

print(f"Factorial : {fact}")
