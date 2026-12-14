def uppercasedict(my_dict):
    key_list = list(my_dict.keys())
    upperlist = []
    for i in range(0, len(key_list)):
        key_list[i] = key_list[i].upper()
        # ch = key_list[i]
        # ch = ch.upper()
        # upperlist.append(ch[i]) #both methods may be used
    #     upperlist.append(key_list[i])
    # return upperlist
    return key_list  # even this may be done


dictionary = {
    "Name": "Karni",
    "Hobby": "Watching Movies",
    "Favourite Movie": "Goodfellas",
}
print(uppercasedict(dictionary))
