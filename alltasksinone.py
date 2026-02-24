from typing import Dict, List

class Student:
    def __init__(self, name: str, surname: str, gender: str):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses: List[str] = []
        self.courses_in_progress: List[str] = []
        self.grades: Dict[str, List[int]] = {}


    def rate_lecture(self, lecturer: "Lecturer", course: str, grade: int):
        if not isinstance(lecturer, Lecturer):
            return "Ошибка"
        if course not in self.courses_in_progress:
            return "Ошибка"
        if course not in lecturer.courses_attached:
            return "Ошибка"
        if not (1 <= grade <= 10):
            return "Ошибка"

        lecturer.grades.setdefault(course, []).append(grade)
        return None

    def average_hw_grade(self) -> float:
        """Средняя оценка за ДЗ по всем курсам."""
        return _average_from_grades(self.grades)

    def __str__(self) -> str:
        in_progress = ", ".join(self.courses_in_progress) if self.courses_in_progress else "-"
        finished = ", ".join(self.finished_courses) if self.finished_courses else "-"
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за домашние задания: {self.average_hw_grade():.1f}\n"
            f"Курсы в процессе изучения: {in_progress}\n"
            f"Завершенные курсы: {finished}"
        )
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_hw_grade() < other.average_hw_grade()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_hw_grade() == other.average_hw_grade()


class Mentor:
    def __init__(self, name: str, surname: str):
        self.name = name
        self.surname = surname
        self.courses_attached: List[str] = []

class Lecturer(Mentor):
    def __init__(self, name: str, surname: str):
        super().__init__(name, surname)
        self.grades: Dict[str, List[int]] = {}

    def average_lecture_grade(self) -> float:
        return _average_from_grades(self.grades)

    def __str__(self) -> str:
        return (
            f"Имя: {self.name}\n"
            f"Фамилия: {self.surname}\n"
            f"Средняя оценка за лекции: {self.average_lecture_grade():.1f}"
        )
    def __lt__(self, other: object) -> bool:
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_lecture_grade() < other.average_lecture_grade()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_lecture_grade() == other.average_lecture_grade()


class Reviewer(Mentor):
    def rate_hw(self, student: Student, course: str, grade: int):
        if not isinstance(student, Student):
            return "Ошибка"
        if course not in self.courses_attached:
            return "Ошибка"
        if course not in student.courses_in_progress:
            return "Ошибка"
        if not (1 <= grade <= 10):
            return "Ошибка"

        student.grades.setdefault(course, []).append(grade)
        return None

    def __str__(self) -> str:
        return f"Имя: {self.name}\nФамилия: {self.surname}"

def _average_from_grades(grades: Dict[str, List[int]]) -> float:
    """Среднее по всем оценкам во всех курсах."""
    all_grades = []
    for course_grades in grades.values():
        all_grades.extend(course_grades)
    return sum(all_grades) / len(all_grades) if all_grades else 0.0


def average_hw_for_course(students: List[Student], course: str) -> float:
    """Средняя оценка за ДЗ по конкретному курсу среди списка студентов."""
    all_grades = []
    for student in students:
        all_grades.extend(student.grades.get(course, []))
    return sum(all_grades) / len(all_grades) if all_grades else 0.0


def average_lectures_for_course(lecturers: List[Lecturer], course: str) -> float:
    """Средняя оценка за лекции по конкретному курсу среди списка лекторов."""
    all_grades = []
    for lecturer in lecturers:
        all_grades.extend(lecturer.grades.get(course, []))
    return sum(all_grades) / len(all_grades) if all_grades else 0.0



# ====== Проверка задания №1 ======

lecturer = Lecturer("Иван", "Иванов")
reviewer = Reviewer("Пётр", "Петров")
print(isinstance(lecturer, Mentor))  # True
print(isinstance(reviewer, Mentor))  # True
print(lecturer.courses_attached)  # []
print(reviewer.courses_attached)  # []

# ====== Полевые испытания + показ необходимых функция ======
student1 = Student("Ольга", "Алёхина", "Ж")
student2 = Student("Руой", "Эман", "М")

lecturer1 = Lecturer("Иван", "Иванов")
lecturer2 = Lecturer("Анна", "Сидорова")

reviewer1 = Reviewer("Пётр", "Петров")
reviewer2 = Reviewer("Мария", "Кузнецова")

student1.courses_in_progress += ["Python", "Java"]
student2.courses_in_progress += ["Python"]

student1.finished_courses += ["Введение в программирование"]
student2.finished_courses += ["Git"]

lecturer1.courses_attached += ["Python", "C++"]
lecturer2.courses_attached += ["Python"]

reviewer1.courses_attached += ["Python", "C++"]
reviewer2.courses_attached += ["Java", "Python"]

# Эксперты ставят оценки студентам
reviewer1.rate_hw(student1, "Python", 9)
reviewer1.rate_hw(student1, "Python", 10)
reviewer2.rate_hw(student1, "Java", 8)

reviewer1.rate_hw(student2, "Python", 7)
reviewer2.rate_hw(student2, "Python", 9)

# Студенты ставят оценки лекторам
student1.rate_lecture(lecturer1, "Python", 7)
student2.rate_lecture(lecturer1, "Python", 10)
student2.rate_lecture(lecturer2, "Python", 9)

 # Примеры ошибок из условия
print(student1.rate_lecture(lecturer1, "Java", 8))  # Ошибка (лектор не прикреплён к Java)
print(student1.rate_lecture(lecturer1, "C++", 8))  # Ошибка (студент не учит C++)
print(student1.rate_lecture(reviewer1, "Python", 6))  # Ошибка (это не Lecturer)

print(lecturer1.grades)  # {'Python': [7, 10]}

# Проверка __str__
print("\n--- PRINT OBJECTS ---")
print(reviewer1)
print()
print(lecturer1)
print()
print(student1)
print()

# проверка сравнения
print("--- СРАВНЕНИЯ ---")
print(student1 > student2)  # сравнение по среднему ДЗ
print(lecturer1 > lecturer2)  # сравнение по среднему за лекции

# Средние по курсу

students = [student1, student2]
lecturers = [lecturer1, lecturer2]

print("\n--- СРЕДНИЕ ПО КУРСУ ---")
print("Средняя оценка ДЗ по Python:", average_hw_for_course(students, "Python"))
print("Средняя оценка лекций по Python:", average_lectures_for_course(lecturers, "Python"))
