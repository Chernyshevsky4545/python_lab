#1
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"


class Student(Person):
    def __init__(self, name, group):
        super().__init__(name)
        self.group = group
        self.grades = []

    def info(self):
        return f"Учень: {self.name}, група: {self.group}"

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
            return True
        return False

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)


s1 = Student("Anna Ivanenko", "IT-10")
s2 = Student("Ivan Petrenko", "IT-10")
print("1 ")
print(s1.info())
print(s2.info())


# 2
class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return f"Викладач: {self.name}, предмет: {self.subject}"


print("\n 2")
p1 = Person("Ivan Komarov")
t1 = Teacher("Olena Kovalenko", "Python")
people = [p1, s1, s2, t1]

for person in people:
    print(person.info())


#3
class Course:
    def __init__(self, title, teacher):
        self.title = title
        self.teacher = teacher
        self.students = []

    def find_student(self, name):
        for student in self.students:
            if student.name.lower() == name.lower():
                return student
        return None

    def add_student(self, student):
        if self.find_student(student.name) is not None:
            print("Такий студент уже є.")
            return False
        self.students.append(student)
        return True

    def remove_student(self, name):
        student = self.find_student(name)
        if student is not None:
            self.students.remove(student)
            return True
        return False

    def add_grade_to_student(self, name, grade):
        student = self.find_student(name)
        if student is None:
            print("Студента не знайдено.")
            return False
        if not student.add_grade(grade):
            print("Оцінка має бути від 1 до 12.")
            return False
        return True

    def show_students(self):
        print(f"Курс: {self.title}")
        print(f"Викладач: {self.teacher.info()}")
        print("Студенти:")
        if len(self.students) == 0:
            print("Список порожній.")
            return
        for i, student in enumerate(self.students, start=1):
            print(f"{i}. {student.info()} | оцінки: {student.grades}")

    def show_rating(self):
        print("Рейтинг:")
        if len(self.students) == 0:
            print("Немає студентів.")
            return
        ranked = sorted(self.students, key=lambda s: s.average(), reverse=True)
        for i, student in enumerate(ranked, start=1):
            print(f"{i}. {student.name} - {student.average():.2f}")

    def save_to_file(self, filename="course_data.txt"):
        with open(filename, "w", encoding="utf-8") as file:
            for student in self.students:
                grades_text = ",".join(str(g) for g in student.grades)
                print(f"{student.name};{student.group};{grades_text}", file=file)

    def load_from_file(self, filename="course_data.txt"):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        name, group, grades_text = line.split(";")
                        student = Student(name, group)
                        if grades_text:
                            for g in grades_text.split(","):
                                student.add_grade(int(g))
                        self.add_student(student)
                    except ValueError:
                        print("Помилка формату рядка у файлі.")
        except FileNotFoundError:
            print("Файл ще не створено, починаємо з порожнього списку.")


print("\n 3")
demo_course = Course("Python", t1)
demo_course.add_student(Student("Anna Ivanenko", "IT-10"))
demo_course.add_student(Student("Ivan Petrenko", "IT-10"))
demo_course.add_student(Student("Olha Melnyk", "IT-10"))
demo_course.add_student(Student("Maksym Bondar", "IT-10"))
demo_course.remove_student("Ivan Petrenko")
demo_course.show_students()


#4
print("\n 4")
course = Course("Python", Teacher("Olena Kovalenko", "Python"))
course.load_from_file()

while True:
    print("\n1 - Показати курс")
    print("2 - Додати студента")
    print("3 - Видалити студента")
    print("4 - Знайти студента")
    print("5 - Виставити оцінку")
    print("6 - Показати рейтинг")
    print("7 - Зберегти дані")
    print("0 - Вихід")

    choice = input("Ваш вибір: ")

    if choice == "1":
        course.show_students()
    elif choice == "2":
        name = input("ПІБ: ").strip()
        group = input("Група: ").strip()
        if name and group:
            course.add_student(Student(name, group))
        else:
            print("Поля не можуть бути порожніми.")
    elif choice == "3":
        name = input("ПІБ для видалення: ").strip()
        if course.remove_student(name):
            print("Студента видалено.")
        else:
            print("Студента не знайдено.")
    elif choice == "4":
        name = input("ПІБ для пошуку: ").strip()
        student = course.find_student(name)
        if student:
            print(f"{student.info()}, середній бал: {student.average():.2f}")
        else:
            print("Учня не знайдено.")
    elif choice == "5":
        name = input("ПІБ студента: ").strip()
        try:
            grade = int(input("Оцінка (1-12): "))
            if course.add_grade_to_student(name, grade):
                print("Оцінку додано.")
        except ValueError:
            print("Потрібно ввести ціле число.")
    elif choice == "6":
        course.show_rating()
    elif choice == "7":
        course.save_to_file()
        print("Дані збережено.")
    elif choice == "0":
        break
    else:
        print("Невідомий пункт меню.")
