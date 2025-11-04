from functools import reduce

def sum_of_squares_even(numbers):
    # Filter even numbers
    even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
    print(f"Even numbers: {even_numbers}")
    
    # Map to squares
    squares = list(map(lambda x: x ** 2, even_numbers))
    print(f"Squares of even numbers: {squares}")
    
    # Reduce to sum
    if squares:
        total = reduce(lambda x, y: x + y, squares)
        print(f"Sum of squares of even numbers: {total}")
        return total
    else:
        print("No even numbers found")
        return 0

# Test the function
numbers = list(map(int, input("Enter integers separated by space: ").split()))
sum_of_squares_even(numbers)