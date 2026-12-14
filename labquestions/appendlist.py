def append_list(list1 , list2):
    list1.extend(list2) #append only allows a single element hence we have used extend
    return list1

my_list = [1 , 2 , 3]
second_list = [4 , 5 , 6]

print(my_list)
print(second_list)

print(append_list(my_list , second_list))