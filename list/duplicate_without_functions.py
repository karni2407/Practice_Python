mylist = [23, 55, 34, 22, 23, 17, 82, 55, 12, 55, 55, 55, 17]
new_list = []
print(mylist)
i = 0

while i < len(mylist):
    j = 0
    found =  False

    while j < len(new_list):
        if mylist[i] == mylist[j]:
            found = True
            break
        j += 1

    if not found:
        new_list.append(mylist[i])
    i += 1

print(new_list)

