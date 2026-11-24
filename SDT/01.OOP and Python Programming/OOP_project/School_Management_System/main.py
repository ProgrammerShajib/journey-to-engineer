from school import School
from subject import Subject
from classroom import ClassRoom
from person import Person
from person import Teacher , Student , Person

school = School("ABC","DHAKA")

# Adding class 
eight = ClassRoom("Eight")
nine = ClassRoom("Nine")
ten = ClassRoom("Ten")

school.add_classroom(eight)
school.add_classroom(nine)
school.add_classroom(ten)

# Adding student
rahim = Student("Rahim",eight)
Karim = Student("Karim",nine)
rakib = Student("Rakib",nine)
mahi = Student("Mahi",ten)

school.student_admission(rahim)
school.student_admission(Karim)
school.student_admission(rakib)
school.student_admission(mahi)

# Adding Teacher
sowrov = Teacher("Sowrov")
songket = Teacher("Songket")
sajib = Teacher("Sajib")
reto = Teacher("Reto")



# Adding subject 

physics = Subject("Physics",sowrov)
chemistry = Subject("Chemistry",songket)
math = Subject("Math",sajib)
biology = Subject("Biology",reto)

eight.add_subject(physics)
eight.add_subject(chemistry)
eight.add_subject(math)
eight.add_subject(biology)

nine.add_subject(physics)
nine.add_subject(chemistry)
nine.add_subject(math)
nine.add_subject(biology)

ten.add_subject(chemistry)
ten.add_subject(physics)
ten.add_subject(math)
ten.add_subject(biology)

eight.take_semester_final()
nine.take_semester_final()
ten.take_semester_final()
# eight.take_semester_final()

print(school)