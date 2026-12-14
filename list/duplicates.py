mylist = [23 , 45 , 66 , 99 , 33 , 54 , 22 , 23 , 54 , 12 , 14 , 66 ]
print(mylist)

i = 0

while i < len(mylist):
    num = mylist[i]
    if mylist.count(num) >= 2:
        mylist.remove(num)
    else:
        i += 1

print(mylist)
