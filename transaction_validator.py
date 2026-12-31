# Defining the minimum balance required for a transaction to be valid
MINIMUM_BALANCE = 5500

# Defining a function to validate the transaction based on the account balance
def validate_transaction(balance, amount):

    if amount <= 0:
        return "Failed: Invalid transaction amount."
    
    elif amount > balance:
        return "Failed: Insufficient balance."
    
    elif balance - amount < MINIMUM_BALANCE:
        return "Failed: Minimum balance required."

    else:
        return "transaction sucessful"


# Defining the main function
def main():

    print("Welcome to the Transaction Validator!")

    # Taking the account balance and transaction amount as input from the user

    try:
        balance = float(input("Enter the amount balance: "))
        amount = float(input("Enter the transaction amount: "))

        result = validate_transaction(balance, amount)


        print(result)

    except ValueError:
        print("Error: Please enter a valid numbers")

# Entry point of the program

if __name__ == "__main__":
    main()
    