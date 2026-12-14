num = int(input("Enter a number = "))
revnum = 0
rem = 0

while num > 0:
    rem = num % 10
    revnum = (revnum * 10) + rem
    num = num // 10

print(revnum) 