students = {}
attendance = {}

def add_student():
    name = input("Enter student name: ")
    students[name] = []
    print(f"{name} added successfully!")

def mark_attendance():
    date = input("Enter date (DD-MM-YYYY): ")
    
    for student in students:
        status = input(f"{student} (P/A): ").upper()
        if student not in attendance:
            attendance[student] = []
        attendance[student].append((date, status))

def view_attendance():
    for student, records in attendance.items():
        print(f"\nAttendance for {student}:")
        for record in records:
            print(f"Date: {record[0]} - {record[1]}")

def menu():
    while True:
        print("\n--- Student Attendance Tracker ---")
        print("1. Add Student")
        print("2. Mark Attendance")
        print("3. View Attendance")
        print("4. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            add_student()
        elif choice == "2":
            mark_attendance()
        elif choice == "3":
            view_attendance()
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

menu()