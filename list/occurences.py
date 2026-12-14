mylist = [23, 55, 34, 22, 23, 17, 82, 55, 12, 55]
print(mylist)
choice = int(input("Enter the value whose number of occurences in this list you want counted = "))
i = 0
c = 0
while i < len(mylist):
    if choice in mylist:
        ch = mylist[i]
        if ch == choice:
            c = mylist.count(ch)
            print(f"{choice} appears {c} times in the list.")
            break
    else:
        print(f"Invalid choice , {choice} was not found in the list.")
        break
    i += 1

            
