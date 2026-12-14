num = int(input("Enter a number = "))
revnum = 0
print(f"Your Number = {num}")
length = len(str(num))

for i in range(length):
    if num == 0:
        break
    rem = num % 10
    revnum = (revnum * 10) + rem
    num =  num // 10

print(f"Reversed number = {revnum}")  
