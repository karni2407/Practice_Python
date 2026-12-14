num = [12, 7, 23, 45, 8, 12, 31, 7, 19, 5, 23, 14, 45]
new_list = []
print(num)
i = 0
for i in range(0,len(num)):
    found = False
    j = 0
    for j in range(0,len(new_list)):
        if num[i] == new_list[j]:
            found = True
            break

    if not found:
        new_list.append(num[i])


print(new_list)
