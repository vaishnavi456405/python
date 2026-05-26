class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def display(self):
        print(f"Roll No: {self.roll}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print("-" * 20)


students = []


# Add Student
def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
        name = input("Enter Name: ")
        marks = float(input("Enter Marks: "))

        s = Student(roll, name, marks)
        students.append(s)

        print("Student Added Successfully!")

    except ValueError:
        print("Invalid Input!")


# View Students
def view_students():
    if len(students) == 0:
        print("No Students Found")
    else:
        for s in students:
            s.display()


# Search Student
def search_student():
    roll = int(input("Enter Roll Number to Search: "))

    found = False

    for s in students:
        if s.roll == roll:
            s.display()
            found = True
            break

    if not found:
        print("Student Not Found")


# Delete Student
def delete_student():
    roll = int(input("Enter Roll Number to Delete: "))

    for s in students:
        if s.roll == roll:
            students.remove(s)
            print("Student Deleted")
            return

    print("Student Not Found")


# Save Data to File
def save_to_file():
    file = open("students.txt", "w")

    for s in students:
        data = f"{s.roll},{s.name},{s.marks}\n"
        file.write(data)

    file.close()

    print("Data Saved Successfully")


# Load Data from File
def load_from_file():
    try:
        file = open("students.txt", "r")

        for line in file:
            roll, name, marks = line.strip().split(",")

            s = Student(int(roll), name, float(marks))
            students.append(s)

        file.close()

    except FileNotFoundError:
        pass


# Main Menu
def menu():

    load_from_file()

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Save to File")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            save_to_file()

        elif choice == "6":
            save_to_file()
            print("Thank You!")
            break

        else:
            print("Invalid Choice")


menu()