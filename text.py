# Q10: Read text file, count word frequency, store in another file

import re
from collections import Counter

def count_word_frequency(input_file, output_file):
    """
    Read text file, count word frequency, and save results to output file
    """
    try:
        # Read the input file
        with open(input_file, 'r', encoding='utf-8') as file:
            text = file.read()
        
        # Convert to lowercase and extract words (removing punctuation)
        words = re.findall(r'\b[a-z]+\b', text.lower())
        
        # Count word frequency
        word_freq = Counter(words)
        
        # Sort by frequency (descending) and then alphabetically
        sorted_freq = sorted(word_freq.items(), key=lambda x: (-x[1], x[0]))
        
        # Write results to output file
        with open(output_file, 'w', encoding='utf-8') as file:
            file.write("WORD FREQUENCY ANALYSIS\n")
            file.write("="*50 + "\n\n")
            file.write(f"Total words: {len(words)}\n")
            file.write(f"Unique words: {len(word_freq)}\n\n")
            file.write("Word\t\t\tFrequency\n")
            file.write("-"*50 + "\n")
            
            for word, freq in sorted_freq:
                file.write(f"{word:<20}\t{freq}\n")
        
        print(f"✓ Successfully processed '{input_file}'")
        print(f"✓ Results saved to '{output_file}'")
        print(f"✓ Total words: {len(words)}")
        print(f"✓ Unique words: {len(word_freq)}")
        
        # Display top 10 most frequent words
        print("\nTop 10 most frequent words:")
        for i, (word, freq) in enumerate(sorted_freq[:10], 1):
            print(f"{i}. {word}: {freq}")
        
        return word_freq
        
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found!")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


# Demo program with sample content
if _name_ == "_main_":
    # Create a sample input file
    sample_text = """
    Python is a powerful programming language. Python is easy to learn.
    Many developers love Python because Python is versatile and efficient.
    Python programming is used in web development, data science, and automation.
    Learning Python opens many career opportunities. Python is the future.
    """
    
    # Write sample text to input file
    with open('input.txt', 'w', encoding='utf-8') as f:
        f.write(sample_text)
    
    print("="*60)
    print("WORD FREQUENCY COUNTER")
    print("="*60 + "\n")
    
    # Process the file
    count_word_frequency('input.txt', 'word_frequency.txt')
    
    print("\n" + "="*60)
    print("Check 'word_frequency.txt' for detailed results")
    print("="*60)