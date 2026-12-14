# Question: Library Late Fee Calculator

# Write a Python program to calculate the late fee for returning a library book.

# Rules:

# - If the book is returned within 7 days, there is no fine.
# - If the book is returned after 7 days but within 14 days, a fine of ₹10
# per day is charged for the days beyond 7.
# - If the book is returned after 14 days, a fine of ₹20 per day is charged for the days beyond 14.

days = int(input("Enter the number of days = "))
fine = 0
if days <= 7:
    print(f"There will be no fine since the book was returned in {days} days")

elif days > 7 and days <= 14:
    fine = (days - 7) * 10
    print(
        f"There will be a fine of rupees {fine} for returning the book after {days} days"
    )

elif days > 14:
    fine = (7 * 10) + (days - 14) * 20  # 7 x 10 to account for the 7 extra days after day 7 which would be rupees 10 per day
    print(f"There will be a fine of rupees {fine} for returning the book after {days} days")
