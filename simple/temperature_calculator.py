print("Choose 1 for Celsius(C) , 2 for Fahrenheit and 3 for Kelvin = ")
n = int(input("Enter your choice = "))
if n == 1:
    c = float(input("Enter the temperature in Celsius = "))
    f = (c * 9 / 5) + 32
    k = c + 273.15
    print("The temperature in Fahrenheit is ", f, "F")
    print("The temperature in Kelvin is ", k, "K")
elif n == 2:
    f = float(input("Enter the temperature in Fahrenheit = "))
    c = (f - 32) * 5 / 9
    k = c + 273.15
    print("The temperature in Celsius is ", c, "C")
    print("The temperature in Kelvin is ", k, "K")
elif n == 3:
    k = float(input("Enter the temperature in Kelvin = "))
    c = k - 273.15
    f = (c * 9 / 5) + 32
    print("The temperature in Celsius is ", c, "C")
    print("The temperature in Fahrenheit is ", f, "F")
else:
    print("Invalid choice")
