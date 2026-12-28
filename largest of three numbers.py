
# User will enter three numbers and the program will find the largest number among them.
a = float(input("Enter the number: "))
b = float(input("Enter the number: "))
c = float(input("Enter the number: "))

# This is a simple program to find the largest of three numbers.

# It will check the conditions and print the largest number among the three numbers entered by the user.
if a > b and a > c:
    print("The largest number is: ", a)

# It will check the conditions and print the second largest number among the three numbers entered by the user.
elif b > a and b > c:
    print("The largest number is: ", b)

# If neither a nor b is the largest, then c must be the largest.
else:
    print("The largest number is: ", c)