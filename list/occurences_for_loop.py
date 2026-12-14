mylist = [23, 55, 34, 22, 23, 17, 82, 55, 12, 55, 55, 55, 23, 17]
print(mylist)
choice = int(input("Enter the number whose occurences you want to calculate = "))
i = 0

for i in range(0,len(mylist)):
    if choice in mylist:
        c = mylist.count(choice)
        print(f"The number {choice} appears {c} times in the list.")
        break
    else:
        print("Invalid option , please only mention a number found in the list!")