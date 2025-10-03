def calculate_grade_and_feedback(score, attendance, assignments_completed):
    """
    Demonstrates nested conditionals and complex boolean logic
    """
    # Input validation using conditionals
    if not (0 <= score <= 100):
        return "Invalid score. Must be between 0 and 100."
    
    if not (0 <= attendance <= 100):
        return "Invalid attendance. Must be between 0 and 100."
    
    # Complex conditional logic with multiple criteria
    if score >= 90 and attendance >= 95 and assignments_completed >= 8:
        grade = "A+"
        feedback = "Outstanding performance!"
    elif score >= 85 and attendance >= 90 and assignments_completed >= 7:
        grade = "A"
        feedback = "Excellent work!"
    elif score >= 80 and (attendance >= 85 or assignments_completed >= 6):
        grade = "B+"
        feedback = "Very good performance!"
    elif score >= 75 and attendance >= 80:
        grade = "B"
        feedback = "Good work, keep it up!"
    elif score >= 70 or (attendance >= 90 and assignments_completed >= 5):
        grade = "C+"
        feedback = "Satisfactory, but room for improvement."
    elif score >= 60:
        grade = "C"
        feedback = "Needs improvement in multiple areas."
    else:
        grade = "F"
        feedback = "Significant improvement required."
    
    # Additional conditional feedback
    if attendance < 75:
        feedback += " Attendance is concerning."
    
    if assignments_completed < 5:
        feedback += " Complete more assignments."
    
    return f"Grade: {grade} - {feedback}"

# Test different scenarios
test_cases = [
    (95, 98, 9),    # Perfect student
    (85, 85, 6),    # Good student
    (70, 95, 8),    # High attendance, average score
    (45, 60, 3),    # Struggling student
    (88, 70, 4),    # Good score, poor attendance
]

for score, attendance, assignments in test_cases:
    result = calculate_grade_and_feedback(score, attendance, assignments)
    print(f"Score: {score}, Attendance: {attendance}%, Assignments: {assignments}")
    print(f"Result: {result}\n")

# Challenge: Add more complex conditions
def advanced_grading_system(scores_list, extra_credit=False):
    """
    Practice with conditional logic on collections
    """
    if not scores_list:  # Check for empty list
        return "No scores provided"
    
    average = sum(scores_list) / len(scores_list)
    
    # Conditional logic with list analysis
    if len(scores_list) < 3:
        return "Insufficient data for grading"
    
    # Check for improvement trend
    improving = True
    for i in range(1, len(scores_list)):
        if scores_list[i] < scores_list[i-1]:
            improving = False
            break
    
    # Complex grading with multiple factors
    if average >= 90 and improving and extra_credit:
        return f"A+ (Average: {average:.1f}) - Excellent improvement!"
    elif average >= 85 and (improving or extra_credit):
        return f"A (Average: {average:.1f}) - Great work!"
    elif average >= 75:
        return f"B (Average: {average:.1f}) - Good performance"
    elif average >= 65:
        return f"C (Average: {average:.1f}) - Needs improvement"
    else:
        return f"F (Average: {average:.1f}) - Requires significant work"

# Test the advanced system
print("Advanced Grading System:")
print(advanced_grading_system([70, 75, 80, 85, 90], True))
print(advanced_grading_system([90, 85, 80, 75], False))
