my_list = [23, 54, 76, 2, 3, 99, 10]
print(my_list)
new_list = []
length = len(my_list)
i = length - 1

while i > -1:
    ch = my_list[i]
    new_list.append(ch)
    i -= 1

print(new_list)

# positive indexing ^

rev_list = []
temp = 1

while temp <= length:
    rev_list.append(my_list[-temp])
    temp += 1

print(rev_list)
#negative indexing ^