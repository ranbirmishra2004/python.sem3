# Q13: Count odd numbers from a CSV file containing single column of integers

import csv

def count_odd_numbers(csv_filename):
    """
    Read CSV file with integers and count how many are odd
    """
    try:
        odd_count = 0
        even_count = 0
        total_count = 0
        odd_numbers = []
        
        # Read CSV file
        with open(csv_filename, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            
            # Skip header if present
            header = next(csv_reader, None)
            
            for row in csv_reader:
                if row:  # Skip empty rows
                    try:
                        # Get the first column value and convert to integer
                        number = int(row[0].strip())
                        total_count += 1
                        
                        if number % 2 != 0:  # Check if odd
                            odd_count += 1
                            odd_numbers.append(number)
                        else:
                            even_count += 1
                            
                    except ValueError:
                        print(f"Warning: Skipping invalid value: {row[0]}")
                        continue
        
        # Display results
        print("\n" + "="*60)
        print("ODD NUMBER COUNT RESULTS")
        print("="*60)
        print(f"Total numbers processed : {total_count}")
        print(f"Odd numbers count       : {odd_count}")
        print(f"Even numbers count      : {even_count}")
        print(f"Odd percentage          : {(odd_count/total_count*100):.2f}%")
        print("="*60)
        
        if odd_count > 0 and odd_count <= 20:
            print(f"\nOdd numbers found: {odd_numbers}")
        elif odd_count > 20:
            print(f"\nFirst 20 odd numbers: {odd_numbers[:20]}")
            print(f"... and {odd_count - 20} more")
        
        return odd_count, even_count, total_count
        
    except FileNotFoundError:
        print(f"Error: File '{csv_filename}' not found!")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def create_sample_csv(filename, count=50):
    """Create a sample CSV file with integers"""
    import random
    
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Number'])  # Header
        
        # Generate random numbers
        for _ in range(count):
            writer.writerow([random.randint(1, 200)])
    
    print(f"✓ Sample CSV file '{filename}' created with {count} numbers")


# Demo program
if __name__ == "__main__":
    print("="*60)
    print("CSV ODD NUMBER COUNTER")
    print("="*60 + "\n")
    
    csv_file = 'numbers.csv'
    
    # Create sample CSV file
    print("Creating sample CSV file...")
    create_sample_csv(csv_file, 30)
    
    # Display sample data
    print("\nSample data from CSV:")
    print("-"*30)
    with open(csv_file, 'r') as f:
        lines = f.readlines()[:11]  # Show first 10 numbers + header
        for line in lines:
            print(line.strip())
        if len(f.readlines()) > 10:
            print("...")
    print("-"*30)
    
    # Count odd numbers
    print("\nProcessing CSV file...")
    result = count_odd_numbers(csv_file)
    
    if result:
        odd, even, total = result
        print(f"\n✓ Successfully processed {total} numbers")
        print(f"✓ Found {odd} odd numbers and {even} even numbers")
    
    print("\n" + "="*60)
    
    # Alternative: User can provide their own CSV file
    print("\nTo use your own CSV file:")
    print("1. Create a CSV with numbers in the first column")
    print("2. Update the csv_file variable with your filename")
    print("3. Run: count_odd_numbers('your_file.csv')")
    print("="*60)