def sortlist(list1):
    length = len(list1)
    i = 0
    for i in range(0,length):
        ch = list1[i]
        ch.sort()
    list1.sort()
    return list1


mylist = [[8, 6, 9], [3, 8, 0], [5, 1, 7]]
print(mylist)
print(sortlist(mylist))
mylist2 = [[10,50,200] , [20,43,2] , [9,63,200]]
print("----------------------")
print(mylist2)
print(sortlist(mylist2))
