class School:
    def __init__(self, name , address):
        self.name = name 
        self.address = address
        self.teachers = {}  # "Bangla" : Teachers
        self.classrooms = {} # "eight" = classroom

    def add_classroom(self,classroom):
        self.classrooms[classroom.name] = classroom
    def add_teacher(self, subject, teacher):
        self.teachers[subject] = teacher
    def student_admission(self,student):
        classname = student.classroom.name
        self.classrooms[classname].add_student(student)


    @staticmethod
    def calculate_grade( marks):
        if marks>= 80:
            return 'A+'
        elif marks >= 70 and marks < 80:
            return 'A'
        elif marks >= 60 and marks < 70:
            return 'A-'
        elif marks >= 50 and marks < 60:
            return 'B'
        elif marks >= 40 and marks < 50:
            return 'C'
        elif marks >= 33 and marks < 40:
            return 'D'
        else:
            return 'F'
    @staticmethod
    def grade_to_value(grade):
        grad_map = {
            "A+" : 5.00,
            "A" : 4.00,
            "A-" :3.50,
            "B" : 3.00,
            "C" : 2.00,
            "D" : 1.00,
            "F" : 0.00,
        }
        return grad_map[grade]

    @staticmethod
    def value_to_grade(value):
        if value>=4.50 and value <= 5.00:
            return "A+"
        elif value>=3.50 and value < 4.50:
            return "A"
        elif value>=3.00 and value < 3.50:
            return "A-"
        elif value>=2.50 and value < 3.00:
            return "B"
        elif value>= 2.00 and value < 2.50:
            return "C"
        elif value>=1.0 and value <= 2.00:
            return "D"
        else:
            return "F"

    def __repr__(self):
        #all Classrooms
        for key in self.classrooms.keys():
            print(key)

        # all Students
        print("All Students")
        result = ''
        for key , value in self.classrooms.items():
            result += f'-------{key.upper()} Classrooms Students\n'
            for student in value.students:
                result += f"{student.name}\n" 
        print(result)
            
        # all Teachers
        # all Subjects
        subject = ''
        for key , value in self.classrooms.items():
            subject += f'-------{key.upper()} Classrooms Students\n'
            for student in value.students:
                subject += f"{student.name}\n" 
        print(subject)

        # all Student Results
        print("Student Result")

        for key, value in self.classrooms.items():
            for student in value.students:
                for k, i in student.marks.items():
                    print(student.name,k,i,student.subject_grade[k])
                print(student.calculate_final_grade())                    
        return ''
