import datetime

def date_input(date):
    today = datetime.datetime(date[0] , date[1] , date[2])
    if today.day % 2 == 0:
        return "True"
    else:
        return "False"

while True:
    your_date = []
    year = int(input("Enter your chosen year = "))
    your_date.append(year)
    month = int(input("Enter your chosen month = "))
    if month < 1 or month > 12:
        print("Invalid month number!")
        break
    else:
        your_date.append(month)
    day = int(input("Enter your chosen day = "))
    if day < 1 or day > 31:
        print("Invalid day number!")
        break
    else:
        your_date.append(day)
    print(your_date)
    print(date_input(your_date))
    break
        

