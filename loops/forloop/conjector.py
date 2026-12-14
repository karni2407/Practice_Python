num = int(input("Enter a number = "))
print(num)
for i in range(100):
    if num == 1:
        print(num)
        break
    elif num % 2 == 0:
        num = num // 2
        print(num)
    else:
        num = (num * 3) + 1
        print(num)