from collections import Counter

#Task 3.1
students = {}

def add_student(student_id, name, grade, major):
    students[student_id] = {
        "name": name,
        "grade": grade,
        "major": major
    }

def get_student(student_id):
    return students.get(student_id, "Student not found")

def update_grade(student_id, new_grade):
    if student_id in students:
        students[student_id]["grade"] = new_grade

def display_students():
    for sid, info in students.items():
        print(sid, info)

add_student("2025-001", "audrey", "A", "CS")
add_student("2025-002", "theo", "B", "IT")
add_student("2025-003", "vonne", "C", "IS")

update_grade("2025-002", "A")
display_students()


#Task 3.2

text = "ma penge pera, ma ano ulam?"
words = text.lower().replace(".", "").split()

frequency = Counter(words)

print("\nWord Frequencies:")
for word, count in frequency.most_common():
    print(word, count)

print("Most Common Word:", frequency.most_common(1)[0])

