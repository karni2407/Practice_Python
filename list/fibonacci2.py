num = int(input("Enter the number of iterations of which you want the series to be displayed = "))
fibonacci_list = []
first = 0
second = 1
temp = first + second
i = 0

while i < num:
    fibonacci_list.append(first)
    first = second
    second = temp
    temp = first + second
    i += 1

print(fibonacci_list)