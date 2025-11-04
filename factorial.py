def factorial(n):
    # Base case
    if n == 0 or n == 1:
        return 1
    # Recursive case
    else:
        return n * factorial(n - 1)

# Test the function
num = int(input("Enter a non-negative integer: "))
if num < 0:
    print("Please enter a non-negative integer")
else:
    result = factorial(num)
    print(f"Factorial of {num} is {result}")