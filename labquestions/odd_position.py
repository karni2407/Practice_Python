def odd_position(str1):
    odd = str1[0::2]
    return odd


word = input("Enter a word = ")
print(odd_position(word))
