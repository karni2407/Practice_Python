mylist = [23, 55, 34, 22, 23, 17, 82, 55, 12, 55, 55, 55, 17]
new_list = []
print(mylist)
length = len(mylist)
i = 0

for i in range(0,length):
    j = 0
    found = False
    for j in range(0,len(new_list)):
        if mylist[i] == new_list[j]:
            found = True
            break

    if not found:
        new_list.append(mylist[i])

print(new_list)