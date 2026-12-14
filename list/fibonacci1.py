num = int(input("Enter the range till which you want the sequence displayed = "))
fibonacci_list = []
first = 0
second = 1
temp = first + second

while first <= num:
    fibonacci_list.append(first)
    first = second
    second = temp
    temp = first + second

print(fibonacci_list)