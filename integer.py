def list_operations(numbers):
    print(f"Original List: {numbers}")
    
    # Remove duplicates
    unique_list = list(set(numbers))
    print(f"After removing duplicates: {unique_list}")
    
    # Sort in ascending order
    ascending = sorted(unique_list)
    print(f"Sorted in ascending order: {ascending}")
    
    # Sort in descending order
    descending = sorted(unique_list, reverse=True)
    print(f"Sorted in descending order: {descending}")
    
    # Second largest and smallest
    if len(unique_list) >= 2:
        second_largest = ascending[-2]
        second_smallest = ascending[1]
        print(f"Second largest element: {second_largest}")
        print(f"Second smallest element: {second_smallest}")
    else:
        print("Not enough unique elements to find second largest/smallest")

# Accept input
numbers = list(map(int, input("Enter integers separated by space: ").split()))
list_operations(numbers)