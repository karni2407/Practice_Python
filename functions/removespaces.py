def remove_spaces(word):
    word = word.strip()
    word = list(word)
    print(word)
    new_list = []
    for i in range(0,len(word)):
        ch = word[i]
        if ch == " ":
            continue
        else:
            new_list.append(ch)

    print(new_list)
    new_word = "".join(new_list)
    return new_word

name = input("Enter your full name = ")
print(name)
print(remove_spaces(name))
