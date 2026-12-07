from os import name


class StudentManager:

    def __init__(self):
        self.students = {}

    # Add a new student
 
    def add_student(self, student_id, name, marks):

        if not isinstance(student_id, int) or isinstance(student_id, bool) or student_id <= 0:
            raise ValueError("Student ID must be a positive integer")

        if student_id in self.students:
            raise ValueError("Student ID already exists")

        if not isinstance(name, str) or not name.strip():
            raise ValueError("Student name cannot be empty")

        if not isinstance(marks, (int, float)) or isinstance(marks, bool) or not 0 <= marks <= 100:
            raise ValueError("Marks must be between 0 and 100")

        self.students[student_id] = {
            "id": student_id,
            "name": name,
            "marks": marks
        }


    # Retrieve a student
    def get_student(self, student_id):
        return self.students.get(student_id)

    # Update student details
    def update_student(self, student_id, name=None, marks=None):
        if student_id not in self.students:
            raise KeyError("Student not found")

        if name is not None:
            if not isinstance(name, str) or not name.strip():
                raise ValueError("Student name cannot be empty")
            self.students[student_id]["name"] = name

        if marks is not None:
            if not isinstance(marks, (int, float)) or isinstance(marks, bool) or not 0 <= marks <= 100:
                raise ValueError("Marks must be between 0 and 100")
            self.students[student_id]["marks"] = marks

    # Delete a student
    def delete_student(self, student_id):
        if student_id not in self.students:
            raise KeyError("Student not found")

        del self.students[student_id]

    # List all students
    def list_students(self):
        return list(self.students.values())

    def search_student(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Search name cannot be empty")

        search_name = name.strip().casefold()

        return [
            student for student in self.students.values()
            if search_name in student["name"].casefold()
        ]

    def calculate_average(self):
        if not self.students:
            return 0

        total = sum(student["marks"] for student in self.students.values())
        return total / len(self.students)

    def sort_by_marks(self):
        return sorted(
            self.students.values(),
            key=lambda student: student["marks"],
            reverse=True
    )



