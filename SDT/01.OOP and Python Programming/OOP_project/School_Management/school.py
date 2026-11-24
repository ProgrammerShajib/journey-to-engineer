
class School:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.classrooms = {}

    def add_classroom(self, classroom):
        self.classrooms[classroom.name] = classroom

    def student_admission(self, student):
        classname = student.classroom.name
        self.classrooms[classname].add_student(student)


 

 
