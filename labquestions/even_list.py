def even_list(list1):
    newlist = list1[1::2]
    return newlist

mylist = [1 , 44 , 22 , 64 , 9 , 87 , 55 , 66 , 57 , 54]
print(mylist)
print(even_list(mylist))
