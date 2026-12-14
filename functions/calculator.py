def calculator(a,b):
    print("--------Choose the functions you want to use given below--------")
    print("""
1 for Addition 
2 for Subtraction 
3 for Multiplication 
4 for Division 
5 for Floor Division 
6 for Modulus 
Exit \n\n""")

    while True:
        choice = (input("Your Choice : ")).strip()    
        if choice == "1":
            sum_num = a + b
            print(f"The sum of {a} and {b} is {sum_num}")
        elif choice == "2":
            if a > b:
                difference = a - b
                print(f"The difference between {a} and {b} is {difference}")
            else:
                difference = b - a
                print(f"The difference between {b} and {a} is {difference}")
        elif choice == "3":
            product = a * b
            print(f"The product of {a} and {b} is {product}")
        elif choice == "4":
            if a > b:
                quotient = a / b
                print(f"The quotient of {a} by {b} is {quotient}")
            else:
                quotient = b / a
                print(f"The quotient of {b} by {a} is {quotient}")
        elif choice == "5":
            if a > b:
                quotient = a // b
                print(f"The quotient of {a} by {b} is {quotient}")
            else:
                quotient = b // a
                print(f"The quotient of {b} by {a} is {quotient}")
        elif choice == "6":
            if a > b:
                remainder = a % b
                print(f"The remainder of {a} by {b} is {remainder}")
            else:
                remainder = b % a
                print(f"The remainder of {b} by {a} is {remainder}")
        elif choice.lower() == "exit":
            return "Goodbye!"
        else:
            print("Wrong Input!")
            continue

print("Enter two numbers upon which the calculator may perform the chosen functions\n")
print("--------NO NEGATIVE INTEGERS OR 0 ALLOWED--------\n\n")

while True:
    num1 = int(input("Enter the first number = "))
    num2 = int(input("Enter the second number = "))
    if num1 > 0 and num2 > 0:
        print(calculator(num1,num2))
        break
    else:
        print("Wrong Input!")
        continue


            
            

    