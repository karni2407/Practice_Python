import datetime

def get_date():
    today = str(datetime.datetime.now())
    date = today.split(" ")
    date = date[0]
    return date

def age_calculator(d1,m1,y1):
    date1 = get_date()
    date1 = date1.split("-")
    y = int(date1[0])
    m = int(date1[1])
    d = int(date1[2])
    current_year = y
    y -= y1
    if m1 < m:
        m -= m1
    elif m1 > m:
        m = 12 - (m1 - m)
        y -= 1

    if d1 < d:
        d -= d1
    elif d1 > d:
        if m == 1:
            d = (31 + d) - d1
            m = 12
            y -= 1
        elif m == 3 or m == 5 or m == 7 or m == 8 or m == 10 or m == 12:
            d = (31 + d) - d1
            m -= 1
        elif m == 4  or m == 6 or m == 9 or m == 11:
            d = (30 + d) - d1
            m -= 1
        elif m == 2:
            if current_year % 400 == 0 or (current_year % 4 == 0 and current_year % 100 != 0):
                d = (29 + d) - d1
                m -= 1
            else:
                d = (28 + d) - d1
                m -= 1

    return f"Age is {y} years , {m} months and {d} days"

def get_values():
    print("Enter your date of birth below")
    while True:
        year = int(input("Enter the year = "))
        month = int(input("Enter the month = "))
        if month > 12 or month < 1:
            print(f"{month} is an incorrect value")
            continue
        day = int(input("Enter the day = "))
        if day > 31 or day < 1:
            print(f"{day} is an incorrect value")
            continue
        break

    return age_calculator(day,month,year)

print(get_values())





    

