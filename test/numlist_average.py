num_list = []
num = 0
sum = 0
avg = 0

print("Just type 'stop' when you're done entering numbers.")
print("---------------------------------------------------")
while True:
    choice = input("Enter a number = ")
    if choice.isdigit():
        num = int(choice)
        num_list.append(num)
    elif choice.lower() == "stop":
        break
    else:
        print("Wrong Input")
        continue

print(num_list)
i = 0

for i in range(0,len(num_list)):
    ch = num_list[i]
    sum = sum + ch

avg = sum // len(num_list)
print(avg)


    