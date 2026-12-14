def bmi_calculator():
    print("--------BMI CALCULATOR--------\n")
    print("""
Choose
1 for Kilograms(kg)/Metres(m) -- Metric System
2 for Pounds(lbs)/Inches(in) -- Imperial System
3 for Exit\n\n""")

    while True:
        try:
            choice = int(input("Enter your choice : "))

            if choice == 1:
                weight = float(input("Enter your weight in kilograms = "))
                height = float(input("Enter your height in metres = "))
                bmi = weight / (height * height)
                print(
                    f"Your Body Mass Index(BMI) for {weight}kg and {height}m is {bmi:.2f}"
                )

            elif choice == 2:
                weight = float(input("Enter your weight in pounds = "))
                height = float(input("Enter your height in inches = "))
                bmi = (weight * 703) / (height * height)
                print(
                    f"Your Body Mass Index(BMI) for {weight}lbs and {height}in is {bmi:.2f}"
                )

            elif choice == 3:
                return "Goodbye!"

            else:
                print("Invalid Input!")
                continue

            if bmi < 18.5:
                return "You are underweight"
            elif bmi < 25:
                return "Your weight is normal and you are healthy"
            elif bmi < 30:
                return "You are overweight"
            else:
                return "You are obese"

        except ValueError:
            print("Wrong Data Type Value Entered!")


print(bmi_calculator())
