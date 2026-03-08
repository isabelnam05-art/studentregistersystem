# Student Registration System

class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age

class StudentRegistration:
    def __init__(self):
        self.students = {}

    def add_student(self, student_id, name, age):
        if student_id not in self.students:
            self.students[student_id] = Student(student_id, name, age)
            print(f'Student {name} added.')
        else:
            print('Student ID already exists.')

    def delete_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            print('Student deleted.')
        else:
            print('Student not found.')

    def list_students(self):
        for student in self.students.values():
            print(f'Student ID: {student.student_id}, Name: {student.name}, Age: {student.age}')

    def update_student(self, student_id, name=None, age=None):
        if student_id in self.students:
            if name:
                self.students[student_id].name = name
            if age:
                self.students[student_id].age = age
            print('Student information updated.')
        else:
            print('Student not found.')

# Example usage of the StudentRegistration class
registration = StudentRegistration()
registration.add_student(1, 'John Doe', 20)
registration.list_students()
registration.update_student(1, age=21)
registration.list_students()
registration.delete_student(1)
registration.list_students()