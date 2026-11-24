import random
from grade_utils import GradeCalculator
class Person:
    def __init__(self, name):
        self.name = name 
        
class Student(Person):
    def __init__(self, name,classroom):
        super().__init__(name)
        self.classroom = classroom
        self.marks = {}
        self.subject_grade = {}
        self.grade = None

    def calculate_final_grade(self):
        if not self.subject_grade:
            self.grade = "F"
            return f"{self.name} Final Grade: F with GPA: 0.00"

        total_points = 0

        for grade in self.subject_grade.values():
            point = GradeCalculator.grade_to_value(grade)
            total_points += point

        gpa = total_points / len(self.subject_grade)
        self.grade = GradeCalculator.value_to_grade(gpa)
        return f"{self.name} final grade: {self.grade} with  GPA: {gpa:.2f}"


class Teacher(Person):
    def __init__(self, name):
        super().__init__(name)

    def evaluate_exam(self):
        return random.randint(50, 100)


    
 