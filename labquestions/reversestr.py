def reverse_word(str1):
    length = len(str1)
    rev = ""
    i = 0
    for i in range(length - 1 , -1 , -1):
        rev = rev + str1[i]

    return rev
word = input("Enter a word = ")
print(reverse_word(word))