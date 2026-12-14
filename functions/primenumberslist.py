def prime_numbers(my_list):
    prime_list = []
    i = 0
    for i in range(0,len(my_list)):
        ch = my_list[i]
        if ch < 2:
            continue
        j = 2
        for j in range(2,ch):
            if ch % j == 0:
                break
        else:
            prime_list.append(ch)
    
    return prime_list


num_list = [2 , 55 , 86 , 92 , 63 , 46 , 57 , 54]
print(prime_numbers(num_list))
