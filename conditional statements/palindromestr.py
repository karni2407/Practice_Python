word = input("Enter a word : ")
rev = word[::-1]

if word == rev:
    print(f"{word} is a palindrome string ")
else:
    print(f"{word} is not a palindrome string ")