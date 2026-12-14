def odd_indices(list1):
    length = len(list1)
    i = 0
    for i in range(0,length):
        if i % 2 != 0:
            list1[i] = 0
        else:
            pass

    return list1

mylist = [8, 6, 9, 3, 8, 0, 5, 1, 7]
print(mylist)
print(odd_indices(mylist))
