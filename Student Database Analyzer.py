students = [
    {"name": "Aakil", "age": 20, "marks": 85},
    {"name": "Sara", "age": 22, "marks": 90},
    {"name": "John", "age": 19, "marks": 75}
]

def average_marks():
    total = sum(s["marks"] for s in students)
    print("Average marks:", total / len(students))

def top_student():
    best = max(students, key=lambda s: s["marks"])
    print("Top student:", best["name"], "-", best["marks"])

def show_students():
    for s in students:
        print(s["name"], "| Age:", s["age"], "| Marks:", s["marks"])

while True:
    print("\n--- Student Analyzer ---")
    print("1. Show students")
    print("2. Average marks")
    print("3. Top student")
    print("4. Exit")

    choice = input("Choose: ")

    if choice == "1":
        show_students()
    elif choice == "2":
        average_marks()
    elif choice == "3":
        top_student()
    elif choice == "4":
        break
    else:
        print("Invalid choice!")
