# Q11: Replace all occurrences of a word in file and save to new file

def replace_word_in_file(input_file, output_file, old_word, new_word):
    """
    Read text file, replace all occurrences of old_word with new_word,
    and save modified content to output file
    """
    try:
        # Read the input file
        with open(input_file, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Count occurrences before replacement
        count = content.lower().count(old_word.lower())
        
        if count == 0:
            print(f"Word '{old_word}' not found in the file.")
            return False
        
        # Replace word (case-insensitive)
        import re
        # Use word boundaries to match whole words only
        pattern = re.compile(r'\b' + re.escape(old_word) + r'\b', re.IGNORECASE)
        modified_content = pattern.sub(new_word, content)
        
        # Write modified content to output file
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write(modified_content)
        
        print(f"✓ Successfully replaced {count} occurrence(s) of '{old_word}'")
        print(f"✓ Modified content saved to '{output_file}'")
        
        return True
        
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found!")
        return False
    except Exception as e:
        print(f"Error: {e}")
        return False


def replace_word_interactive(input_file, output_file):
    """Interactive version - asks user for words to replace"""
    try:
        old_word = input("Enter the word to replace: ").strip()
        new_word = input("Enter the replacement word: ").strip()
        
        if not old_word or not new_word:
            print("Error: Both words must be non-empty!")
            return False
        
        return replace_word_in_file(input_file, output_file, old_word, new_word)
        
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
        return False


# Demo program
if __name__ == "__main__":
    # Create a sample input file
    sample_text = """Python is a versatile programming language.
Python is widely used in data science and machine learning.
Many programmers prefer Python because Python is easy to learn.
Python has a simple syntax and Python supports multiple programming paradigms.
Learning Python can help you build amazing applications with Python."""
    
    input_filename = 'original.txt'
    output_filename = 'modified.txt'
    
    # Write sample text to input file
    with open(input_filename, 'w', encoding='utf-8') as f:
        f.write(sample_text)
    
    print("="*60)
    print("WORD REPLACEMENT PROGRAM")
    print("="*60 + "\n")
    
    print("Original content saved to 'original.txt'")
    print("\nOriginal Content:")
    print("-" * 60)
    print(sample_text)
    print("-" * 60 + "\n")
    
    # Example 1: Programmatic replacement
    print("Example 1: Replacing 'Python' with 'Java'")
    print("-" * 60)
    replace_word_in_file(input_filename, output_filename, 'Python', 'Java')
    
    print("\nModified Content:")
    print("-" * 60)
    with open(output_filename, 'r', encoding='utf-8') as f:
        print(f.read())
    print("-" * 60 + "\n")
    
    # Example 2: Interactive mode (uncomment to use)
    # print("\nInteractive Mode:")
    # print("-" * 60)
    # replace_word_interactive(input_filename, 'interactive_output.txt')
    
    print("\n" + "="*60)
    print("Check 'modified.txt' for the updated content")
    print("="*60)