"""
Q15: Division program with exception handling
"""

def divide_numbers():
    try:
        # Get user input
        num1 = input("Enter the first number (numerator): ")
        num2 = input("Enter the second number (denominator): ")
        
        # Convert to float
        numerator = float(num1)
        denominator = float(num2)
        
        # Perform division
        result = numerator / denominator
        
        print(f"\nResult: {numerator} / {denominator} = {result}")
        
    except ValueError:
        print("\nError: Invalid input! Please enter valid numbers.")
        
    except ZeroDivisionError:
        print("\nError: Cannot divide by zero!")
        
    except Exception as e:
        print(f"\nUnexpected error occurred: {type(e)._name_} - {e}")
        
    finally:
        print("Division operation completed.\n")


if __name__ == "__main__":
    print("=" * 50)
    print("Division Program with Exception Handling")
    print("=" * 50)
    
    while True:
        divide_numbers()
        
        choice = input("Do you want to perform another division? (yes/no): ").lower()
        if choice not in ['yes', 'y']:
            print("Thank you for using the division program!")
            break