def calculator():
    print("simple calculator")
    print("1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")

    while True:
        try:
            choice=int(input("Enter your choice(1/2/3/4):"))
            if choice not in [1,2,3,4]:
                print("invalid choice. Please choose a valid option")
                continue

            num1 =float(input("Enter first number:"))
            num2 =float(input("Enter second number:"))

            if choice==1:
                print(f"{num1}+{num2}={num1+num2}")
            elif choice==2:
                print(f"{num1}-{num2}={num1-num2}")   
            elif choice==3:
                print(f"{num1}*{num2}={num1*num2}")
            elif choice==4:
                if num2==0:
                    print("Error:Division by zero is not allowed")
                else:
                    print(f"{num1}/{num2}={num1/num2}")

    cont= input("Do you want to continue? (y/n):")
    if cont.lower()!='y':
      "break"
exceptValueError:
print("invalid input value.Please enter a number.")