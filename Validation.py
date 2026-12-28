# Define the registration validation function 
def validate_registration(name, email, password, confirm_password):

    # Validate username
    if len(name.strip()) < 3:
        return "Username must be at least 3 characters long."

    # Basic Email Validation 
    if "@" not in email or  "." not in email:
        return "Failed: Invalid email address."

    # Age Validation
    if age < 18:
        return "Failed: You must be at least 18 years old to register."

    # Password Validation
    if len(password) < 8:
        return "Failed: Password must be at least 8 characters long."

    # Compare both passwords to ensure they match
    if password != confirm_password:
        return "Failed: Passwords do not match"

    return "Success: Registration successful."

# User input for registration
name = input("Enter your name: ")
email = input("Enter your email: ")
age = int(input("Enter your age: "))    
password = input("Enter your password: ")
confirm_password = input("Confirm your password: ")

# Call the validation function and print the result
result = validate_registration(name, email, password, confirm_password)

print(result)

