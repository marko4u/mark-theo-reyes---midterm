import pickle

#Task 4.1
students = {
    "2025-001": {"name": "audrey", "grade": "A", "major": "CS"},
    "2025-002": {"name": "theo", "grade": "B", "major": "IT"}
}

def save_records(filename):
    with open(filename, "wb") as file:
        pickle.dump(students, file)

def load_records(filename):
    with open(filename, "rb") as file:
        return pickle.load(file)

def export_to_text(filename):
    with open(filename, "w") as file:
        for sid, info in students.items():
            file.write(f"{sid}: {info}\n")

save_records("students.pkl")
loaded_students = load_records("students.pkl")
export_to_text("students.txt")

print("Records Saved, Loaded, and Exported")


#Task 4.2
try:
    with open("sample.txt", "w") as file:
        file.write("Hello World\n")

    with open("sample.txt", "a") as file:
        file.write("Appended Line\n")

    with open("sample.txt", "r") as file:
        print("\nFile Content:")
        print(file.read())

except FileNotFoundError:
    print("File not found!")
