num = int(input("Enter the number whose table you want to print = "))
i = 1
print(f"--------Table of {num}--------\n")
for i in range(1,13):
    print(f"{i} x {num} = {i * num}")