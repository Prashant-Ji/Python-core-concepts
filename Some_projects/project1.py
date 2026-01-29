'''Create a Python program that acts as a Student Progress Tracker. This program will:

Ask the user to enter their name, age, and three exam scores.

Calculate the average score.

Use conditional statements to assign a letter grade:

A: 90 and above
B: 80 – 89
C: 70 – 79
F: below 70

Store the student's information in a dictionary.

Use a tuple for grade categories and a set for bonus student names.'''


def student_progress_tracker():
    # Ask for user input
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    scores = []
    for i in range(3):
        score = float(input(f"Enter score {i + 1}: "))
        scores.append(score)

    # Calculate average score
    average_score = sum(scores) / len(scores)

    # Assign letter grade
    if average_score >= 90:
        grade = 'A'
    elif average_score >= 80:
        grade = 'B'
    elif average_score >= 70:
        grade = 'C'
    else:
        grade = 'F'

    # Store information in a dictionary
    student_info = {
        'name': name,
        'age': age,
        'scores': scores,
        'average': average_score,
        'grade': grade
    }

    # Define grade categories and bonus students
    grade_categories = ('A', 'B', 'C', 'F')
    bonus_students = {'Alice', 'Bob', 'Charlie'}

    # Print summary
    print(f"\nStudent Name: {student_info['name']}\nAge: {student_info['age']}\nScores: {student_info['scores']}\nAverage Score: {student_info['average']:.2f}\nFinal Grade: {student_info['grade']}")

    # Bonus message
    if student_info['name'] in bonus_students:
        print("Congratulations! You are eligible for a bonus!")

    # Promising student message
    if student_info['average'] > 85 and student_info['age'] < 18:
        print("Promising student!")

# Run the tracker
student_progress_tracker()