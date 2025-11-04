"""
Q19: Create NumPy 2D array, compute sums, convert to Pandas DataFrame with normalization
Requires: pip install numpy pandas
"""

import numpy as np
import pandas as pd

def create_sample_array():
    """Create a sample 2D NumPy array"""
    print("="*70)
    print("Creating Sample 2D NumPy Array")
    print("="*70)
    
    # Create a 5x4 array with random integers
    np.random.seed(42)  # For reproducibility
    array = np.random.randint(10, 100, size=(5, 4))
    
    print("\nOriginal 2D Array:")
    print(array)
    print(f"\nShape: {array.shape}")
    print(f"Data type: {array.dtype}")
    
    return array


def compute_sums(array):
    """Compute row-wise and column-wise sums"""
    print("\n" + "="*70)
    print("Computing Row-wise and Column-wise Sums")
    print("="*70)
    
    # Row-wise sum (sum along columns, axis=1)
    row_sums = np.sum(array, axis=1)
    print("\nRow-wise Sums (sum of each row):")
    for i, row_sum in enumerate(row_sums):
        print(f"Row {i}: {row_sum}")
    
    # Column-wise sum (sum along rows, axis=0)
    col_sums = np.sum(array, axis=0)
    print("\nColumn-wise Sums (sum of each column):")
    for i, col_sum in enumerate(col_sums):
        print(f"Column {i}: {col_sum}")
    
    # Total sum
    total_sum = np.sum(array)
    print(f"\nTotal Sum of all elements: {total_sum}")
    
    return row_sums, col_sums


def convert_to_dataframe(array):
    """Convert NumPy array to Pandas DataFrame"""
    print("\n" + "="*70)
    print("Converting to Pandas DataFrame")
    print("="*70)
    
    # Create DataFrame with custom column names
    df = pd.DataFrame(
        array,
        columns=[f'Feature_{i+1}' for i in range(array.shape[1])],
        index=[f'Sample_{i+1}' for i in range(array.shape[0])]
    )
    
    print("\nDataFrame:")
    print(df)
    
    print("\nDataFrame Info:")
    print(df.info())
    
    print("\nBasic Statistics:")
    print(df.describe())
    
    return df


def normalize_dataframe(df):
    """Perform normalization on the DataFrame"""
    print("\n" + "="*70)
    print("Normalization Processing")
    print("="*70)
    
    # Min-Max Normalization (scales values between 0 and 1)
    print("\n1. Min-Max Normalization (0-1 scaling):")
    df_minmax = (df - df.min()) / (df.max() - df.min())
    print(df_minmax)
    
    # Z-score Normalization (Standardization)
    print("\n2. Z-score Normalization (Standardization):")
    df_zscore = (df - df.mean()) / df.std()
    print(df_zscore)
    
    # L2 Normalization (row-wise)
    print("\n3. L2 Normalization (Row-wise):")
    df_l2 = df.div(np.sqrt((df**2).sum(axis=1)), axis=0)
    print(df_l2)
    
    return df_minmax, df_zscore, df_l2


def additional_processing(df):
    """Perform additional DataFrame operations"""
    print("\n" + "="*70)
    print("Additional Processing")
    print("="*70)
    
    # Add row sums and column means
    df_extended = df.copy()
    df_extended['Row_Sum'] = df.sum(axis=1)
    
    print("\nDataFrame with Row Sums:")
    print(df_extended)
    
    # Add column means as a new row
    col_means = df.mean()
    print("\nColumn Means:")
    print(col_means)
    
    # Filter rows where Feature_1 > 50
    print("\nFiltered rows (Feature_1 > 50):")
    filtered_df = df[df['Feature_1'] > 50]
    print(filtered_df)
    
    # Correlation matrix
    print("\nCorrelation Matrix:")
    correlation = df.corr()
    print(correlation)
    
    return df_extended


def interactive_mode():
    """Allow user to input custom array"""
    print("\n" + "="*70)
    print("Custom Array Input")
    print("="*70)
    
    try:
        rows = int(input("\nEnter number of rows: "))
        cols = int(input("Enter number of columns: "))
        
        if rows <= 0 or cols <= 0:
            print("Please enter positive numbers!")
            return
        
        print(f"\nEnter {rows * cols} values (space-separated):")
        values = list(map(float, input().split()))
        
        if len(values) != rows * cols:
            print(f"Error: Expected {rows * cols} values, got {len(values)}")
            return
        
        # Create array from user input
        array = np.array(values).reshape(rows, cols)
        
        print("\nYour 2D Array:")
        print(array)
        
        # Perform operations
        row_sums, col_sums = compute_sums(array)
        df = convert_to_dataframe(array)
        normalize_dataframe(df)
        
    except ValueError as e:
        print(f"Invalid input: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


def main():
    print("="*70)
    print("NumPy Array Processing with Pandas DataFrame")
    print("="*70)
    
    while True:
        print("\nChoose an option:")
        print("1. Run with Sample Array")
        print("2. Create Custom Array")
        print("3. Exit")
        
        try:
            choice = int(input("\nEnter your choice (1-3): "))
            
            if choice == 1:
                # Create sample array
                array = create_sample_array()
                
                # Compute sums
                row_sums, col_sums = compute_sums(array)
                
                # Convert to DataFrame
                df = convert_to_dataframe(array)
                
                # Normalize
                df_minmax, df_zscore, df_l2 = normalize_dataframe(df)
                
                # Additional processing
                df_extended = additional_processing(df)
                
                print("\n" + "="*70)
                print("Processing Complete!")
                print("="*70)
                
            elif choice == 2:
                interactive_mode()
                
            elif choice == 3:
                print("\nExiting program. Goodbye!")
                break
            else:
                print("Invalid choice! Please enter 1, 2, or 3.")
        
        except ValueError:
            print("Invalid input! Please enter a number.")
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user.")
            break


if __name__ == "__main__":
    main()