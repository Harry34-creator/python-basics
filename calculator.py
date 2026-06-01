def calculator (num1,num2):
    num1=float(input("Enter first number: "))
    num2=float(input("Enter second number: "))
    valid_operators=["+","-","*","/"]
    operator=input("Enter operator(+,-,*,/): ")
    if operator in valid_operators:
        if operator=="+":
            result=num1+num2
        elif operator=="-":
            result=num1-num2
        elif operator=="*":
            result=num1*num2
        elif operator=="/":
            if num2!=0:
                result=num1/num2
            else:
                print("Error: Division by zero is not allowed.")
                return
        print(f"The result of {num1} {operator} {num2} is: {result}")
    else:
        print("Invalid operator. Please choose from +, -, *, /.")
calculator(0,0)

