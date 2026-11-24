
from person import Student, Teacher
from classroom import ClassRoom
from school import School
from subject import Subject
from grade_utils import GradeCalculator


# ==========================================
# 1. CREATE SCHOOL
# ==========================================

school = School("ABC School", "Chattogram")


# ==========================================
# 2. CREATE CLASSROOMS
# ==========================================

eight = ClassRoom("Eight")
nine = ClassRoom("Nine")


# ==========================================
# 3. ADD CLASSROOMS TO SCHOOL
# ==========================================

school.add_classroom(eight)
school.add_classroom(nine)


# ==========================================
# 4. CREATE STUDENTS
# ==========================================

rahim = Student("Rahim", eight)
karim = Student("Karim", nine)


# ==========================================
# 5. STUDENT ADMISSION
# ==========================================

school.student_admission(rahim)
school.student_admission(karim)


# ==========================================
# 6. CREATE TEACHERS
# ==========================================

teacher1 = Teacher("Mr. Rahman")
teacher2 = Teacher("Mr. Karim")


# ==========================================
# 7. CREATE SUBJECTS
# ==========================================

physics = Subject("Physics", teacher1)
chemistry = Subject("Chemistry", teacher2)


# ==========================================
# 8. CONDUCT EXAM
# ==========================================

physics.exam([rahim, karim])
chemistry.exam([rahim, karim])


# ==========================================
# 9. CHECK SUBJECT-WISE MARKS
# ==========================================

print("\n========== STUDENT MARKS ==========")

print("Rahim's Marks:", rahim.marks)
print("Karim's Marks:", karim.marks)


# ==========================================
# 10. CHECK SUBJECT-WISE GRADES
# ==========================================

print("\n========== SUBJECT GRADES ==========")

print("Rahim's Grades:", rahim.subject_grade)
print("Karim's Grades:", karim.subject_grade)


# ==========================================
# 11. CALCULATE FINAL GPA AND GRADE
# ==========================================

print("\n========== FINAL RESULTS ==========")

print(rahim.calculate_final_grade())
print("Rahim's Final Grade:", rahim.grade)

print(karim.calculate_final_grade())
print("Karim's Final Grade:", karim.grade)
