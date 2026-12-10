class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self._grades = {}

    # Add a grade with validation
    def add_grade(self, course_code, score):
        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100.")

        self._grades[course_code] = score

    # Calculate student's average grade
    def get_average(self):
        if not self._grades:
            return 0.0

        return sum(self._grades.values()) / len(self._grades)

    # Return formatted student information
    def __repr__(self):
        return (
            f"ID: {self.student_id} | "
            f"{self.name} | "
            f"GPA Avg: {self.get_average():.1f}%"
        )


class Course:
    def __init__(self, course_code, title):
        self.course_code = course_code
        self.title = title
        self.enrolled_students = []

    # Enroll a student
    def enroll_student(self, student):
        if not isinstance(student, Student):
            raise TypeError("Only Student objects can be enrolled.")

        if student in self.enrolled_students:
            print("Student is already enrolled.")
            return

        self.enrolled_students.append(student)
        print(f"{student.name} enrolled in {self.title}.")

    # Calculate class average for this course
    def get_class_average(self):
        scores = [
            student._grades[self.course_code]
            for student in self.enrolled_students
            if self.course_code in student._grades
        ]

        if not scores:
            return 0.0

        return sum(scores) / len(scores)


class StudentManager:
    def __init__(self):
        self.students = {}
        self.courses = {}

    # Add a new student
    def add_student(self, student_id, name):
        if student_id in self.students:
            print("Student ID already exists.")
            return

        student = Student(student_id, name)
        self.students[student_id] = student
        print("Student added successfully.")

    # Create a new course
    def create_course(self, course_code, title):
        if course_code in self.courses:
            print("Course already exists.")
            return

        course = Course(course_code, title)
        self.courses[course_code] = course
        print("Course created successfully.")

    # Enroll a student in a course
    def enroll_student_in_course(self, student_id, course_code):
        if student_id not in self.students:
            print("Student not found.")
            return

        if course_code not in self.courses:
            print("Course not found.")
            return

        student = self.students[student_id]
        course = self.courses[course_code]

        course.enroll_student(student)

    # Record a student's grade
    def record_grade(self, student_id, course_code, score):
        if student_id not in self.students:
            print("Student not found.")
            return

        if course_code not in self.courses:
            print("Course not found.")
            return

        student = self.students[student_id]
        course = self.courses[course_code]

        if student not in course.enrolled_students:
            print("Student is not enrolled in this course.")
            return

        try:
            student.add_grade(course_code, score)
            print("Grade recorded successfully.")
        except ValueError as error:
            print("Error:", error)

    # Find the highest-performing student
    def get_top_student(self):
        if not self.students:
            print("No students available.")
            return None

        top_student = max(
            self.students.values(),
            key=lambda student: student.get_average()
        )

        return top_student

    # Display all students
    def display_students(self):
        print("\n--- STUDENT RECORDS ---")

        if not self.students:
            print("No students found.")
            return

        for student in self.students.values():
            print(student)

    # Display all courses
    def display_courses(self):
        print("\n--- COURSE RECORDS ---")

        if not self.courses:
            print("No courses found.")
            return

        for course in self.courses.values():
            print(
                f"{course.course_code} - {course.title}"
            )
            print(
                f"Enrolled Students: "
                f"{len(course.enrolled_students)}"
            )
            print(
                f"Class Average: "
                f"{course.get_class_average():.1f}%"
            )


# Interactive command-line interface
def main():
    manager = StudentManager()

    while True:
        print("\n====== STUDENT MANAGEMENT SYSTEM ======")
        print("1. Add Student")
        print("2. Create Course")
        print("3. Enroll Student in Course")
        print("4. Record Student Grade")
        print("5. Display All Students")
        print("6. Display All Courses")
        print("7. Display Student Average")
        print("8. Display Course Average")
        print("9. Find Highest-Performing Student")
        print("10. Exit")

        choice = input("Enter your choice (1-10): ")

        if choice == "1":
            student_id = input("Enter Student ID: ")
            name = input("Enter Student Name: ")

            manager.add_student(student_id, name)

        elif choice == "2":
            course_code = input("Enter Course Code: ")
            title = input("Enter Course Title: ")

            manager.create_course(course_code, title)

        elif choice == "3":
            student_id = input("Enter Student ID: ")
            course_code = input("Enter Course Code: ")

            manager.enroll_student_in_course(
                student_id, course_code
            )

        elif choice == "4":
            student_id = input("Enter Student ID: ")
            course_code = input("Enter Course Code: ")

            try:
                score = float(input("Enter Student Score: "))

                manager.record_grade(
                    student_id, course_code, score
                )

            except ValueError:
                print("Please enter a valid numeric score.")

        elif choice == "5":
            manager.display_students()

        elif choice == "6":
            manager.display_courses()

        elif choice == "7":
            student_id = input("Enter Student ID: ")

            if student_id in manager.students:
                student = manager.students[student_id]

                print(
                    f"{student.name}'s Average: "
                    f"{student.get_average():.1f}%"
                )
            else:
                print("Student not found.")

        elif choice == "8":
            course_code = input("Enter Course Code: ")

            if course_code in manager.courses:
                course = manager.courses[course_code]

                print(
                    f"{course.title} Class Average: "
                    f"{course.get_class_average():.1f}%"
                )
            else:
                print("Course not found.")

        elif choice == "9":
            top_student = manager.get_top_student()

            if top_student:
                print("\n--- TOP PERFORMING STUDENT ---")
                print(top_student)

        elif choice == "10":
            print("Exiting Student Management System. Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-10.")


# Run the program
if __name__ == "__main__":
    main()
