my_dict = {}
words = ["ten" , "twenty" , "thirty"]
num = [ 10 , 20 , 30]

my_dict = dict(zip(words , num))

print(my_dict)

dict2 = {"forty": 40 , "fifty": 50 , "sixty": 60}

my_dict.update(dict2)

print(my_dict)