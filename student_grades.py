#Task 1.1

student_names = []
student_grades = []

def add_student(name, grade):
    student_names.append(name)
    student_grades.append(grade)
    print(f"Added {name} with grade {grade}")

def average_grade():
    return sum(student_grades) / len(student_grades)

def highest_grade():
    return max(student_grades)

def display_students():
    print("\nStudent Grades:")
    for i in range(len(student_names)):
        print(f"{student_names[i]}: {student_grades[i]}")

add_student("audrey", 82)
add_student("theo", 97)
add_student("vonne", 75)

display_students()
print("\nAverage Grade:", average_grade())
print("Highest Grade:", highest_grade())


#Task 1.2

numbers = [5, 2, 8, 1, 9, 3]

numbers.sort()
print("\nSorted List:", numbers)
print("Sum:", sum(numbers))
print("Average:", sum(numbers) / len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Length:", len(numbers))


