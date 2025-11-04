# Q12: Find and display line numbers where a word occurs in a text file

import re

def find_word_in_file(filename, search_word):
    """
    Search for a word in file and return all line numbers where it appears
    """
    try:
        line_numbers = []
        
        # Read file line by line
        with open(filename, 'r', encoding='utf-8') as file:
            for line_num, line in enumerate(file, start=1):
                # Search for whole word (case-insensitive)
                pattern = r'\b' + re.escape(search_word) + r'\b'
                if re.search(pattern, line, re.IGNORECASE):
                    line_numbers.append((line_num, line.strip()))
        
        return line_numbers
        
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found!")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def display_results(search_word, line_numbers):
    """Display search results in formatted manner"""
    if line_numbers is None:
        return
    
    if len(line_numbers) == 0:
        print(f"\nWord '{search_word}' not found in the file.")
        return
    
    print(f"\n✓ Word '{search_word}' found in {len(line_numbers)} line(s):")
    print("="*70)
    print(f"{'Line No.':<10} {'Content'}")
    print("-"*70)
    
    for line_num, content in line_numbers:
        # Highlight the search word in the output
        highlighted = re.sub(
            r'\b' + re.escape(search_word) + r'\b',
            f"{search_word.upper()}",
            content,
            flags=re.IGNORECASE
        )
        print(f"{line_num:<10} {highlighted}")
    
    print("="*70)


def search_word_interactive(filename):
    """Interactive mode - get word from user"""
    try:
        search_word = input("\nEnter the word to search: ").strip()
        
        if not search_word:
            print("Error: Search word cannot be empty!")
            return
        
        print(f"\nSearching for '{search_word}' in '{filename}'...")
        line_numbers = find_word_in_file(filename, search_word)
        display_results(search_word, line_numbers)
        
    except KeyboardInterrupt:
        print("\n\nSearch cancelled by user.")


# Demo program
if __name__ == "__main__":
    # Create a sample text file
    sample_text = """Python is a high-level programming language.
It was created by Guido van Rossum in 1991.
Python emphasizes code readability with significant whitespace.
The language provides constructs to enable clear programming.
Python supports multiple programming paradigms.
Object-oriented programming and structured programming are fully supported.
Many large organizations use Python including Google and NASA.
Python is free and open source software.
The Python Package Index (PyPI) hosts thousands of third-party modules.
Python continues to be one of the most popular programming languages."""
    
    filename = 'sample_text.txt'
    
    # Write sample text to file
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(sample_text)
    
    print("="*70)
    print("WORD LINE NUMBER FINDER")
    print("="*70)
    
    print(f"\nSample file '{filename}' created with {len(sample_text.splitlines())} lines.")
    
    # Example 1: Search for "Python"
    print("\n--- Example 1: Searching for 'Python' ---")
    results = find_word_in_file(filename, "Python")
    display_results("Python", results)
    
    # Example 2: Search for "programming"
    print("\n--- Example 2: Searching for 'programming' ---")
    results = find_word_in_file(filename, "programming")
    display_results("programming", results)
    
    # Example 3: Search for word not in file
    print("\n--- Example 3: Searching for 'Java' ---")
    results = find_word_in_file(filename, "Java")
    display_results("Java", results)
    
    # Interactive mode (uncomment to use)
    # print("\n" + "="*70)
    # print("INTERACTIVE MODE")
    # print("="*70)
    # search_word_interactive(filename)
    
    print("\n" + "="*70)