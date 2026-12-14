user_data = {}

while True:
    choice = int(input("Enter : \n\t1. For adding user data \n\t2. For saving and printing the data \n\t="))
    if choice == 1:
        title = input("Enter the title of the data = " )
        data = input("Enter your data = ")
        user_data.update({title:data})
    elif choice == 2:
        print("Data saved successfully!")
        break
    else:
        print("Somting Wong")

print(user_data)