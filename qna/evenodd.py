num = int(input("Enter the number till which you would like the sequence to run = "))
even_list = []
odd_list = []
i = 0

while i <= num:
    if i % 2 == 0:
        even_list.append(i)
    else:
        odd_list.append(i)
    i += 1

print(f"Even List = {even_list}")
print(f"Odd List = {odd_list}")

    