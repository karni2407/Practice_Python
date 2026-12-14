# f = open('data.txt') #by default rt mode(read text)
# data = f.readlines()
# # print(f.readlines()) #converts the file into a list so you should use f.read() function only
# for i in range(len(data)):
#     print(data[i],end='')
# # print(f.read()) #reads the full file
# # print(f.readline()) #reads only the first line
# f.close()

# # all three functions cannot be used in the same program at a time.
# # In the data = readline() line, it converts the text into a list which also includes
# # the new line \n that's why can see 2 spaces between the lines if printed in the loop

# f = open('data.txt','+at') #This is used to add or append to the prexisting text file

# f.writelines("\nHello my name is Karni Singh ")
# f.close()

# f = open('data.txt','w') #This completely removes any prexisting text in the txt file each time you use the function and writes whatever you have typed into the file
# f.writelines("Hello My Name is Karni Singh")
# f.close()

# f = open('data2.txt','x') #x is used when a file is to be created or also creates a new file if the file of that name doesn't exist
# f.write("hello i am a new file")
# f.close()

f = open(
    "data3.txt", "a"
)  # this may also be used to create a new file but must require some text to be added to it.
# This code may also be repeated so that it may keep on adding the same message unlike x which won't allow it to be repeated since the file is already created whereas a only appends to it
f.write("Hello my name is Karni Singh \nThis is a new line")
f.close()
