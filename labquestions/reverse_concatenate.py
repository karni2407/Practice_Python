def rev_concatenate(str1):
    rev = ""
    length = len(str1)
    i = 0
    for i in range(length - 1, -1, -1):
        rev = rev + str1[i]

    newword = str1 + rev
    return newword

word = input("Enter a word = ")
print(rev_concatenate(word))
