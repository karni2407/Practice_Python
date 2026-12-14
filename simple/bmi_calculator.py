print("Choose 1 for kg/m(metric) and 2 for lb/in(imperial) ")
n = int(input("Enter your choice here = "))
if n == 1:
    w = float(input("Enter your weight in kilograms = "))
    h = float(input("Enter your height in metres = "))
    bmi = int(w / (h * h))
elif n == 2:
    w = float(input("Enter your weight in pounds = "))
    h = float(input("Enter your height in inches = "))
    bmi = int(w * 703 / (h * h))
else:
    print("You have made an invalid choice ")

print("Your Body Mass Index is ", bmi)
if bmi < 18.5:
    print("You are underweight ")
elif bmi >= 18.5 and bmi <= 24.9:
    print("Your weight is normal ")
elif bmi >= 25.0 and bmi <= 29.9:
    print("You are overweight ")
else:
    print("You are obese ")
