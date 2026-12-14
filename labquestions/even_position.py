def even_position(str1):
    even = str1[1::2]
    return even

word = input("Enter a word = ")
print(even_position(word))
