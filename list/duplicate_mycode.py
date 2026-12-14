mylist = [23, 45, 66, 99, 33, 54, 22, 23, 54, 12, 14, 66]
print(mylist)
length = len(mylist)
new_list = []
i = 0

while i < length:
    num = mylist[i]
    if mylist.count(num) < 2:
        new_list.append(num)
    elif mylist.count(num) >= 2:
        if num in new_list:
            pass
        else:
            new_list.append(num)
    i += 1


print(new_list)