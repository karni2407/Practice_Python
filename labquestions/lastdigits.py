def last_digits(list1 , i):
    ch = list1[len(list1) - i]
    return ch

mylist = [33, 98, 22, 75, 24, 70]
choice = int(input("Enter the position of the character from the back of the list you want retrieved = "))
print(mylist)
print(last_digits(mylist,choice))
