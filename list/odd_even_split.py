mylist = [65, 64, 32, 4567, 2, 12, 3, 65, 28]
print(mylist)
even_list = []
odd_list = []
length = len(mylist)
i = 0

while i < length:
    ch = mylist[i]
    if ch % 2 == 0:
        even_list.append(ch)
    else:
        odd_list.append(ch)
    i += 1

print(f"Even List = {even_list}")
print(f"Odd List = {odd_list}")

