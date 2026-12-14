def temperature_calculator():
    print("--------TEMPERATURE CALCULATOR--------")
    print("""
Choose
1 for Celsius(C)
2 for Fahrenheit(F)
3 for Kelvin(K)
4 for Exit""")

    while True:
        try:
            choice = int(input("Enter your choice : "))

            if choice == 1:
                celsius = float(input("Enter the temperature in Celsius = "))
                fahrenheit = (celsius * 9/5) + 32
                kelvin = celsius + 273.15
                print(f"The temperature in Fahrenheit is {fahrenheit:.2f}F")
                print(f"The temperature in Kelvin is {kelvin:.2f}K")
                return
            elif choice == 2:
                fahrenheit = float(input("Enter the temperature in Fahrenheit = "))
                celsius = (fahrenheit - 32) * 5/9
                kelvin = celsius + 273.15
                print(f"The temperature in Celsius is {celsius:.2f}C")
                print(f"The temperature in Kelvin is {kelvin:.2f}K")
                return
            elif choice == 3:
                kelvin = float(input("Enter the temperature in Kelvin = "))
                celsius = kelvin - 273.15
                fahrenheit = (celsius * 9/5) + 32
                print(f"The temperature in Celsius is {celsius:.2f}C")
                print(f"The temperature in Fahrenheit is {fahrenheit:.2f}F")
                return
            elif choice == 4:
                return "Goodbye!"
            else:
                print("Invalid Choice!")
                continue
        except ValueError:
            print("Wrong Value Data Type Entered!")

temperature_calculator()
