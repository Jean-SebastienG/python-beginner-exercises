def analyze_text_with_loops(text):
    """
    Demonstrates various loop patterns and control flow
    """
    # Initialize counters
    word_count = 0
    char_count = 0
    vowel_count = 0
    sentence_count = 0
    longest_word = ""
    word_lengths = []
    
    # For loop with string iteration
    vowels = "aeiouAEIOU"
    for char in text:
        char_count += 1
        if char in vowels:
            vowel_count += 1
        if char in '.!?':
            sentence_count += 1
    
    # Split into words and analyze with for loop
    words = text.split()
    for word in words:
        word_count += 1
        
        # Clean word (remove punctuation)
        clean_word = ""
        for char in word:
            if char.isalpha():
                clean_word += char
        
        # Track longest word
        if len(clean_word) > len(longest_word):
            longest_word = clean_word
        
        word_lengths.append(len(clean_word))
    
    # Calculate average word length using loop
    total_length = 0
    for length in word_lengths:
        total_length += length
    
    avg_word_length = total_length / len(word_lengths) if word_lengths else 0
    
    return {
        'words': word_count,
        'characters': char_count,
        'vowels': vowel_count,
        'sentences': sentence_count,
        'longest_word': longest_word,
        'avg_word_length': round(avg_word_length, 2)
    }

def find_patterns_with_while_loops(text):
    """
    Demonstrates while loops and loop control statements
    """
    patterns_found = []
    i = 0
    
    # While loop to find repeated characters
    while i < len(text) - 1:
        if text[i] == text[i + 1]:
            # Found a repeated character
            char = text[i]
            count = 1
            j = i
            
            # Count consecutive occurrences
            while j < len(text) - 1 and text[j] == text[j + 1]:
                count += 1
                j += 1
            
            if count > 1:
                patterns_found.append(f"'{char}' repeated {count + 1} times at position {i}")
            
            i = j + 1  # Skip past this pattern
        else:
            i += 1
    
    return patterns_found

def number_guessing_game():
    """
    Interactive while loop with break and continue
    """
    import random
    
    target = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    print("Guess the number between 1 and 100!")
    print(f"You have {max_attempts} attempts.")
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1}: Enter your guess: "))
        except ValueError:
            print("Please enter a valid number!")
            continue  # Skip to next iteration
        
        attempts += 1
        
        if guess == target:
            print(f"Congratulations! You guessed it in {attempts} attempts!")
            break  # Exit the loop
        elif guess < target:
            print("Too low!")
        else:
            print("Too high!")
        
        # Give hints after several attempts
        if attempts == 3:
            print(f"Hint: The number is {'even' if target % 2 == 0 else 'odd'}")
        elif attempts == 5:
            print(f"Hint: The number is between {max(1, target-10)} and {min(100, target+10)}")
    
    else:  # This runs if while loop completes without break
        print(f"Game over! The number was {target}")

def nested_loops_pattern_generator():
    """
    Demonstrates nested loops for pattern generation
    """
    print("Pattern 1 - Number Triangle:")
    for i in range(1, 6):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()  # New line after each row
    
    print("\nPattern 2 - Multiplication Table:")
    for i in range(1, 6):
        for j in range(1, 6):
            print(f"{i*j:3}", end=" ")
        print()
    
    print("\nPattern 3 - Diamond Pattern:")
    n = 5
    # Upper half
    for i in range(n):
        # Print spaces
        for j in range(n - i - 1):
            print(" ", end="")
        # Print stars
        for j in range(2 * i + 1):
            print("*", end="")
        print()
    
    # Lower half
    for i in range(n - 2, -1, -1):
        # Print spaces
        for j in range(n - i - 1):
            print(" ", end="")
        # Print stars
        for j in range(2 * i + 1):
            print("*", end="")
        print()

# Test all functions
sample_text = "Hello world! This is a test text with some repeated letters like 'oooo' and 'eee'."

print("Text Analysis:")
analysis = analyze_text_with_loops(sample_text)
for key, value in analysis.items():
    print(f"{key.replace('_', ' ').title()}: {value}")

print("\nPattern Detection:")
patterns = find_patterns_with_while_loops(sample_text)
for pattern in patterns:
    print(pattern)

print("\nPattern Generation:")
nested_loops_pattern_generator()

# Uncomment to play the guessing game
# number_guessing_game()
