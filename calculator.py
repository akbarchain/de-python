def calculate(a, b, operator):

    if operator == "+":
        print("Result: ", a + b) 

    elif operator == "-":
        print("Result: ", a - b) 

    elif operator == "*":
         print("Result: ", a * b) 

    elif operator == "/":
         print("Result: ", a / b) 
   
    else:
        print ("Invalid operator")

a = float(input("Enter the first number:"))
b = float(input("Enter the second number:"))

operator = input("Enter the operator (+, -, *, /): ")

calculate(a, b, operator)


 # NOTE : A function must be called after it is defined. herwise, it will throw an error.