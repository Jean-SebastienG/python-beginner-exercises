def safe_calculator():
    """
    Demonstrates comprehensive exception handling
    """
    print("Safe Calculator - Type 'quit' to exit")
    
    while True:
        try:
            # Get user input with validation
            user_input = input("\nEnter calculation (e.g., '10 + 5') or 'quit': ").strip()
            
            if user_input.lower() == 'quit':
                print("Thanks for using the calculator!")
                break
            
            # Parse the input
            parts = user_input.split()
            
            if len(parts) != 3:
                raise ValueError("Invalid format. Use: number operator number")
            
            # Convert to numbers with error handling
            try:
                num1 = float(parts[0])
                operator = parts[1]
                num2 = float(parts[2])
            except ValueError as e:
                raise ValueError(f"Invalid number format: {e}")
            
            # Perform calculation with specific error handling
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    raise ZeroDivisionError("Cannot divide by zero!")
                result = num1 / num2
            elif operator == '**' or operator == '^':
                try:
                    result = num1 ** num2
                except OverflowError:
                    raise OverflowError("Result too large to calculate!")
            elif operator == '%':
                if num2 == 0:
                    raise ZeroDivisionError("Cannot calculate modulo with zero!")
                result = num1 % num2
            else:
                raise ValueError(f"Unsupported operator: {operator}")
            
            # Display result
            print(f"Result: {num1} {operator} {num2} = {result}")
            
        except ValueError as e:
            print(f"Input Error: {e}")
        except ZeroDivisionError as e:
            print(f"Math Error: {e}")
        except OverflowError as e:
            print(f"Calculation Error: {e}")
        except KeyboardInterrupt:
            print("\nCalculation interrupted by user.")
            break
        except Exception as e:
            print(f"Unexpected error: {e}")
            print("Please try again.")

def file_operations_with_exceptions():
    """
    Demonstrates file handling with proper exception management
    """
    def safe_file_reader(filename):
        """Read file with comprehensive error handling"""
        try:
            with open(filename, 'r') as file:
                content = file.read()
                print(f"Successfully read {len(content)} characters from {filename}")
                return content
                
        except FileNotFoundError:
            print(f"Error: File '{filename}' not found.")
            return None
        except PermissionError:
            print(f"Error: No permission to read '{filename}'.")
            return None
        except UnicodeDecodeError as e:
            print(f"Error: Cannot decode file '{filename}': {e}")
            return None
        except Exception as e:
            print(f"Unexpected error reading '{filename}': {e}")
            return None
    
    def safe_file_writer(filename, content):
        """Write file with error handling and cleanup"""
        temp_filename = f"{filename}.tmp"
        
        try:
            # Write to temporary file first
            with open(temp_filename, 'w') as temp_file:
                temp_file.write(content)
            
            # If successful, rename to final filename
            import os
            if os.path.exists(filename):
                os.remove(filename)
            os.rename(temp_filename, filename)
            
            print(f"Successfully wrote to {filename}")
            return True
            
        except PermissionError:
            print(f"Error: No permission to write to '{filename}'.")
        except OSError as e:
            print(f"Error: Cannot write to '{filename}': {e}")
        except Exception as e:
            print(f"Unexpected error writing to '{filename}': {e}")
        finally:
            # Cleanup: remove temp file if it exists
            try:
                import os
                if os.path.exists(temp_filename):
                    os.remove(temp_filename)
                    print("Cleaned up temporary file.")
            except:
                pass  # Ignore cleanup errors
        
        return False
    
    # Test the functions
    print("Testing file operations:")
    
    # Try to read existing file
    content = safe_file_reader("test.txt")
    
    # Try to read non-existent file
    content = safe_file_reader("nonexistent.txt")
    
    # Try to write a file
    test_content = "This is a test file created by our safe file writer."
    safe_file_writer("output.txt", test_content)

def data_processing_with_exceptions():
    """
    Process data with validation and error recovery
    """
    def process_student_grades(grade_strings):
        """Convert grade strings to numbers with error handling"""
        processed_grades = []
        errors = []
        
        for i, grade_str in enumerate(grade_strings):
            try:
                # Clean the input
                cleaned = grade_str.strip()
                
                if not cleaned:
                    raise ValueError("Empty grade")
                
                # Convert to float
                grade = float(cleaned)
                
                # Validate range
                if not (0 <= grade <= 100):
                    raise ValueError(f"Grade {grade} is out of range (0-100)")
                
                processed_grades.append(grade)
                
            except ValueError as e:
                error_msg = f"Position {i}: '{grade_str}' - {e}"
                errors.append(error_msg)
                print(f"Skipping invalid grade: {error_msg}")
                continue
            except Exception as e:
                error_msg = f"Position {i}: Unexpected error with '{grade_str}' - {e}"
                errors.append(error_msg)
                continue
        
        return processed_grades, errors
    
    def calculate_statistics(grades):
        """Calculate statistics with error handling"""
        try:
            if not grades:
                raise ValueError("No valid grades to process")
            
            average = sum(grades) / len(grades)
            highest = max(grades)
            lowest = min(grades)
            
            # Calculate median
            sorted_grades = sorted(grades)
            n = len(sorted_grades)
            if n % 2 == 0:
                median = (sorted_grades[n//2 - 1] + sorted_grades[n//2]) / 2
            else:
                median = sorted_grades[n//2]
            
            return {
                'count': len(grades),
                'average': round(average, 2),
                'median': round(median, 2),
                'highest': highest,
                'lowest': lowest
            }
            
        except Exception as e:
            print(f"Error calculating statistics: {e}")
            return None
    
    # Test data with various issues
    test_grades = [
        "85", "92.5", "78", "", "invalid", "105", "-5", 
        "88.7", "91", "76.5", "abc", "89.2"
    ]
    
    print("Processing student grades:")
    valid_grades, errors = process_student_grades(test_grades)
    
    print(f"\nProcessed {len(valid_grades)} valid grades out of {len(test_grades)} total")
    print(f"Encountered {len(errors)} errors")
    
    if valid_grades:
        stats = calculate_statistics(valid_grades)
        if stats:
            print("\nGrade Statistics:")
            for key, value in stats.items():
                print(f"  {key.title()}: {value}")

# Run the demonstrations
print("=== Exception Handling Demonstrations ===\n")

print("1. File Operations:")
file_operations_with_exceptions()

print("\n2. Data Processing:")
data_processing_with_exceptions()

print("\n3. Interactive Calculator:")
print("(Uncomment the line below to run the interactive calculator)")
# safe_calculator()
