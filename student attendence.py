class Attendance:
    present_count = 0   # class variable to count present students

    def total_students(self, student_id, student_name, department):
        self.student_id = student_id
        self.student_name = student_name
        self.department = department

    def present(self):
        Attendance.present_count += 1

        print("\nStudent Present")
        print("Student ID:", self.student_id)
        print("Student Name:", self.student_name)
        print("Department:", self.department)

    def absent(self):
        print("\nStudent Absent")
        print("Student ID:", self.student_id)
        print("Student Name:", self.student_name)
        print("Department:", self.department)

    @classmethod
    def get_attendance(cls):
        print("\nTotal Students Present:", cls.present_count)


# number of students
n = int(input("Enter number of students: "))

for i in range(n):
    print(f"\nEnter details of student {i+1}")

    student_id = int(input("Enter student id: "))
    student_name = input("Enter student name: ")
    department = input("Enter department: ")

    attendance1 = Attendance()
    attendance1.total_students(student_id, student_name, department)

    status = input("Is student present? (yes/no): ")

    if status.lower() == "yes":
        attendance1.present()
    else:
        attendance1.absent()

# display total present students
Attendance.get_attendance()