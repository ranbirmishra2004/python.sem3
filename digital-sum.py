def digital_sum(n):
    # Base case: single digit number
    if n < 10:
        return n
    # Recursive case: add last digit to digital sum of remaining digits
    else:
        return (n % 10) + digital_sum(n // 10)

# Test the function
num = int(input("Enter an integer: "))
num = abs(num)  # Handle negative numbers
result = digital_sum(num)
print(f"Digital sum of {num} is {result}")