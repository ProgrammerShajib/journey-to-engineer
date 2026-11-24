class GradeCalculator:

    @staticmethod
    def calculate_grade(marks):
        if marks >= 80:
            return "A+"
        elif marks >= 70:
            return "A"
        elif marks >= 60:
            return "A-"
        elif marks >= 50:
            return "B"
        elif marks >= 40:
            return "C"
        elif marks >= 33:
            return "D"
        else:
            return "F"

    @staticmethod
    def grade_to_value(grade):
        grade_points = {
            "A+": 5.00,
            "A": 4.00,
            "A-": 3.50,
            "B": 3.00,
            "C": 2.00,
            "D": 1.00,
            "F": 0.00
        }

        return grade_points[grade]

    @staticmethod
    def value_to_grade(value):
        if value >= 4.50:
            return "A+"
        elif value >= 3.75:
            return "A"
        elif value >= 3.25:
            return "A-"
        elif value >= 2.50:
            return "B"
        elif value >= 1.50:
            return "C"
        elif value >= 0.50:
            return "D"
        else:
            return "F"
    