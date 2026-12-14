good_mood = ["happy" , "relaxed" , "fine"]
bad_mood = ["sad" , "angry" , "hurt"]
print(good_mood)
print(bad_mood)

while True:
    choice = input("Enter your mood from the above given options = ")
    choice = choice.lower()

    if choice in good_mood:
        print(f"The user is feeling {choice}")
        break
    elif choice in bad_mood:
        print(f"The user is feeling {choice}")
        break
    else:
        print(f"{choice} is an invalid choice!")
        continue