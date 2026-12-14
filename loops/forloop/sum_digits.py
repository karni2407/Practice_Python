num = int(input("Enter a number = "))
print(f"Number = {num}")
sum = 0

for i in range(len(str(num))):
    rem = num % 10
    sum = sum + rem
    num = num // 10

print(f"Sum of digits = {sum}")
