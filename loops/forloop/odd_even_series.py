num = int(input("Enter the number range you want to print = "))
e = 0
o = 0

for i in range(0,num + 1):
    if i % 2 == 0:
        print(f"{i} is an even number")
        e += 1
    else:
        print(f"{i} is an odd number")
        o += 1

print(f"Number of even = {e}")
print(f"Number of odd = {o}")
