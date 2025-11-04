# Using For Loop
def fibonacci_for_loop(n):
    print(f"First {n} Fibonacci numbers using For Loop:")
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print("\n")

# Using While Loop
def fibonacci_while_loop(n):
    print(f"First {n} Fibonacci numbers using While Loop:")
    a, b = 0, 1
    count = 0
    while count < n:
        print(a, end=" ")
        a, b = b, a + b
        count += 1
    print("\n")

# Test the functions
n = int(input("Enter the number of Fibonacci numbers to generate: "))
fibonacci_for_loop(n)
fibonacci_while_loop(n)