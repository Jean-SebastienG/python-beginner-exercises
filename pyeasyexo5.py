# Initialize data structures
students = []  # List of student dictionaries
grades_by_subject = {}  # Dictionary mapping subjects to grade lists
unique_subjects = set()  # Set of all subjects offered
class_stats = ()  # Tuple for immutable statistics

def add_student(name, age, student_id, subjects=None):
    """
    Demonstrates list and dictionary operations
    """
    if subjects is None:
        subjects = []
    
    # Create student dictionary
    student = {
        'name': name,
        'age': age,
        'id': student_id,
        'subjects': subjects.copy(),  # Create copy to avoid reference issues
        'grades': {}  # Dictionary to store grades by subject
    }
    
    # Add to students list
    students.append(student)
    
    # Update unique subjects set
    unique_subjects.update(subjects)
    
    # Initialize grade tracking for new subjects
    for subject in subjects:
        if subject not in grades_by_subject:
            grades_by_subject[subject] = []
    
    print(f"Added student: {name} (ID: {student_id})")
    return len(students) - 1  # Return index of added student

def add_grade(student_id, subject, grade):
    """
    Demonstrates nested dictionary operations and list methods
    """
    # Find student by ID using list comprehension
    student = next((s for s in students if s['id'] == student_id), None)
    
    if not student:
        print(f"Student with ID {student_id} not found!")
        return False
    
    if subject not in student['subjects']:
        print(f"Student {student['name']} is not enrolled in {subject}!")
        return False
    
    if not (0 <= grade <= 100):
        print("Grade must be between 0 and 100!")
        return False
    
    # Add grade to student's record
    if subject not in student['grades']:
        student['grades'][subject] = []
    
    student['grades'][subject].append(grade)
    
    # Add to subject-wide grade tracking
    grades_by_subject[subject].append(grade)
    
    print(f"Added grade {grade} for {student['name']} in {subject}")
    return True

def get_student_average(student_id):
    """
    Demonstrates dictionary methods and list operations
    """
    student = next((s for s in students if s['id'] == student_id), None)
    
    if not student:
        return None
    
    all_grades = []
    subject_averages = {}
    
    # Calculate average for each subject
    for subject, grades in student['grades'].items():
        if grades:  # Check if list is not empty
            subject_avg = sum(grades) / len(grades)
            subject_averages[subject] = round(subject_avg, 2)
            all_grades.extend(grades)  # Add all grades to overall list
    
    # Calculate overall average
    overall_avg = sum(all_grades) / len(all_grades) if all_grades else 0
    
    return {
        'student_name': student['name'],
        'subject_averages': subject_averages,
        'overall_average': round(overall_avg, 2),
        'total_grades': len(all_grades)
    }

def analyze_class_performance():
    """
    Demonstrates advanced data structure operations and comprehensions
    """
    if not students:
        print("No students in the system!")
        return
    
    print("=== Class Performance Analysis ===")
    
    # List comprehension to get all student averages
    student_averages = [
        get_student_average(student['id'])['overall_average'] 
        for student in students 
        if get_student_average(student['id'])['overall_average'] > 0
    ]
    
    if not student_averages:
        print("No grades recorded yet!")
        return
    
    # Calculate class statistics
    class_avg = sum(student_averages) / len(student_averages)
    highest_avg = max(student_averages)
    lowest_avg = min(student_averages)
    
    # Dictionary comprehension for subject statistics
    subject_stats = {
        subject: {
            'average': round(sum(grades) / len(grades), 2),
            'highest': max(grades),
            'lowest': min(grades),
            'count': len(grades)
        }
        for subject, grades in grades_by_subject.items() 
        if grades  # Only include subjects with grades
    }
    
    # Set operations to find students in multiple subjects
    students_by_subject = {}
    for student in students:
        for subject in student['subjects']:
            if subject not in students_by_subject:
                students_by_subject[subject] = set()
            students_by_subject[subject].add(student['name'])
    
    # Find students taking multiple subjects (set intersection)
    multi_subject_students = set()
    subject_names = list(students_by_subject.keys())
    
    for i in range(len(subject_names)):
        for j in range(i + 1, len(subject_names)):
            subject1, subject2 = subject_names[i], subject_names[j]
            common_students = students_by_subject[subject1] & students_by_subject[subject2]
            multi_subject_students.update(common_students)
    
    # Display results
    print(f"Class Average: {class_avg:.2f}")
    print(f"Highest Student Average: {highest_avg:.2f}")
    print(f"Lowest Student Average: {lowest_avg:.2f}")
    print(f"Total Students: {len(students)}")
    
    print("\nSubject Statistics:")
    for subject, stats in subject_stats.items():
        print(f"  {subject}:")
        print(f"    Average: {stats['average']}")
        print(f"    Range: {stats['lowest']} - {stats['highest']}")
        print(f"    Total Grades: {stats['count']}")
    
    print(f"\nStudents taking multiple subjects: {len(multi_subject_students)}")
    for student in sorted(multi_subject_students):
        print(f"  - {student}")

def advanced_data_operations():
    """
    Demonstrates advanced list, dict, set, and tuple operations
    """
    print("\n=== Advanced Data Structure Operations ===")
    
    # Tuple unpacking and multiple assignment
    student_info = ("Alice Johnson", 20, "STU001")
    name, age, student_id = student_info  # Tuple unpacking
    print(f"Unpacked: {name}, {age}, {student_id}")
    
    # List slicing and manipulation
    if len(students) >= 3:
        first_three = students[:3]  # First 3 students
        last_two = students[-2:]    # Last 2 students
        every_other = students[::2] # Every other student
        
        print(f"First 3 students: {[s['name'] for s in first_three]}")
        print(f"Last 2 students: {[s['name'] for s in last_two]}")
        print(f"Every other student: {[s['name'] for s in every_other]}")
    
    # Dictionary methods demonstration
    print("\nDictionary operations:")
    sample_grades = {'Math': 85, 'Science': 92, 'English': 78, 'History': 88}
    
    # Get all keys, values, items
    subjects = list(sample_grades.keys())
    grades = list(sample_grades.values())
    items = list(sample_grades.items())
    
    print(f"Subjects: {subjects}")
    print(f"Grades: {grades}")
    print(f"Items: {items}")
    
    # Dictionary comprehension with conditions
    high_grades = {subject: grade for subject, grade in sample_grades.items() if grade >= 85}
    print(f"High grades (>=85): {high_grades}")
    
    # Set operations
    math_students = {'Alice', 'Bob', 'Charlie', 'Diana'}
    science_students = {'Bob', 'Charlie', 'Eve', 'Frank'}
    
    print(f"\nSet operations:")
    print(f"Math students: {math_students}")
    print(f"Science students: {science_students}")
    print(f"Both subjects: {math_students & science_students}")  # Intersection
    print(f"Either subject: {math_students | science_students}")  # Union
    print(f"Only math: {math_students - science_students}")      # Difference
    print(f"Only science: {science_students - math_students}")   # Difference
    print(f"Exclusive (XOR): {math_students ^ science_students}") # Symmetric difference
    
    # Nested data structures
    complex_data = {
        'classes': {
            'Math': {
                'students': ['Alice', 'Bob'],
                'grades': [[85, 90], [78, 82]],
                'teacher': 'Mr. Smith'
            },
            'Science': {
                'students': ['Bob', 'Charlie'],
                'grades': [[92, 88], [85, 90]],
                'teacher': 'Ms. Johnson'
            }
        }
    }
    
    # Accessing nested data
    math_teacher = complex_data['classes']['Math']['teacher']
    bob_math_grades = complex_data['classes']['Math']['grades'][1]  # Bob is index 1
    
    print(f"\nNested data access:")
    print(f"Math teacher: {math_teacher}")
    print(f"Bob's math grades: {bob_math_grades}")

def comprehension_examples():
    """
    Demonstrates list, dict, and set comprehensions
    """
    print("\n=== Comprehension Examples ===")
    
    # List comprehensions
    numbers = list(range(1, 11))
    
    # Basic list comprehension
    squares = [x**2 for x in numbers]
    print(f"Squares: {squares}")
    
    # List comprehension with condition
    even_squares = [x**2 for x in numbers if x % 2 == 0]
    print(f"Even squares: {even_squares}")
    
    # Nested list comprehension
    matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
    print(f"Multiplication matrix: {matrix}")
    
    # Dictionary comprehension
    grade_letters = {
        score: 'A' if score >= 90 else 'B' if score >= 80 else 'C' if score >= 70 else 'F'
        for score in [95, 87, 72, 65, 91]
    }
    print(f"Grade letters: {grade_letters}")
    
    # Set comprehension
    unique_remainders = {x % 3 for x in range(20)}
    print(f"Unique remainders when dividing by 3: {unique_remainders}")
    
    # Generator expression (memory efficient)
    sum_of_squares = sum(x**2 for x in range(1000))  # No intermediate list created
    print(f"Sum of squares 1-999: {sum_of_squares}")

# Demonstration function
def main():
    """
    Main function to demonstrate all data structure concepts
    """
    print("=== Student Management System ===\n")
    
    # Add some students
    add_student("Alice Johnson", 20, "STU001", ["Math", "Science", "English"])
    add_student("Bob Smith", 19, "STU002", ["Math", "History", "Art"])
    add_student("Charlie Brown", 21, "STU003", ["Science", "English", "History"])
    add_student("Diana Prince", 20, "STU004", ["Math", "Science"])
    
    print(f"\nTotal students: {len(students)}")
    print(f"Unique subjects: {sorted(unique_subjects)}")
    
    # Add some grades
    print("\n=== Adding Grades ===")
    grades_to_add = [
        ("STU001", "Math", 85), ("STU001", "Math", 92), ("STU001", "Science", 88),
        ("STU002", "Math", 78), ("STU002", "History", 85), ("STU002", "Art", 95),
        ("STU003", "Science", 90), ("STU003", "English", 87), ("STU003", "History", 82),
        ("STU004", "Math", 94), ("STU004", "Science", 91)
    ]
    
    for student_id, subject, grade in grades_to_add:
        add_grade(student_id, subject, grade)
    
    # Display individual student averages
    print("\n=== Individual Student Performance ===")
    for student in students:
        avg_data = get_student_average(student['id'])
        if avg_data:
            print(f"\n{avg_data['student_name']}:")
            print(f"  Overall Average: {avg_data['overall_average']}")
            print(f"  Subject Averages: {avg_data['subject_averages']}")
            print(f"  Total Grades: {avg_data['total_grades']}")
    
    # Analyze class performance
    analyze_class_performance()
    
    # Demonstrate advanced operations
    advanced_data_operations()
    
    # Show comprehension examples
    comprehension_examples()

# Run the demonstration
if __name__ == "__main__":
    main()
