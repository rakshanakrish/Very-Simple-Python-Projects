from datetime import datetime

students = []
attendance = {}

def add_students():
    num = int(input("How many students to add? "))
    for _ in range(num):
        name = input("Enter student name: ")
        students.append(name)
        attendance[name] = "A"  

def mark_attendance():
    if not students:
        print("No students added yet!")
        return
    print("\n--- Mark Attendance ---")
    for student in students:
        status = input(f"Mark for {student} (P/A): ").upper()
        if status in ["P", "A"]:
            attendance[student] = status
        else:
            print("Invalid input, marked Absent (A) by default.")

def show_report():
    print("\n--- Attendance Report ---")
    for student, status in attendance.items():
        print(f"{student}: {status}")

def save_to_file():
    # Get today's date in YYYY-MM-DD format
    today = datetime.now().strftime("%Y-%m-%d")

    filename = f"attendance_{today}.txt"

    with open(filename, "w") as file:
        file.write(f"Attendance Report ({today})\n")
        file.write("===============================\n")
        for student, status in attendance.items():
            file.write(f"{student}: {status}\n")

    print(f"Report saved to {filename}")

# Main Waterfall Execution Flow
while True:
    print("\n===== Attendance System =====")
    print("1. Add Students")
    print("2. Mark Attendance")
    print("3. Show Report")
    print("4. Save to File")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_students()
    elif choice == "2":
        mark_attendance()
    elif choice == "3":
        show_report()
    elif choice == "4":
        save_to_file()
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Try again.")
