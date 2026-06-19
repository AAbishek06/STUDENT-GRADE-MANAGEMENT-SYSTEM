class Student:
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
    def get_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Fail"
    def display(self):
        print(f"Roll No: {self.roll_no}")
        print(f"Name: {self.name}")
        print(f"Marks: {self.marks}")
        print(f"Grade: {self.get_grade()}")
        print("-" * 25)
class StudentManagement:
    def __init__(self):
        self.students = []
    def add_student(self):
        roll_no = input("Enter Roll No: ")
        name = input("Enter Name: ")
        marks = int(input("Enter Marks: "))
        student = Student(roll_no, name, marks)
        self.students.append(student)
        print("Student added successfully!")
    def view_students(self):
        if not self.students:
            print("No students found.")
        else:
            for student in self.students:
                student.display()
    def search_student(self):
        roll_no = input("Enter Roll No to search: ")
        for student in self.students:
            if student.roll_no == roll_no:
                student.display()
                return
        print("Student not found.")
    def update_marks(self):
        roll_no = input("Enter Roll No to update marks: ")
        for student in self.students:
            if student.roll_no == roll_no:
                new_marks = int(input("Enter new marks: "))
                student.marks = new_marks
                print("Marks updated successfully!")
                return
        print("Student not found.")
system = StudentManagement()
while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        system.add_student()
    elif choice == "2":
        system.view_students()
    elif choice == "3":
        system.search_student()
    elif choice == "4":
        system.update_marks()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")


















        
