# 1
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(
            f"{self.width}x{self.height}; "
            f"площа = {self.area()}, периметр = {self.perimeter()}"
        )

rect1 = Rectangle(5, 3)
rect2 = Rectangle(10, 4)
rect1.info()
rect2.info()


#2
class Student:
    def __init__(self, name, grades=None):
        self.name = name
        self.grades = list(grades) if grades is not None else []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} не додається: має бути в діапазоні 1..12.")

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"

student_demo = Student("Ivan Petrenko")
student_demo.add_grade(10)
student_demo.add_grade(12)
student_demo.add_grade(15)
student_demo.add_grade(9)
print(student_demo)


# 3
s1 = Student("Anna", [11, 11, 11])
s2 = Student("Ivan", [9, 10])
s3 = Student("Olha", [11, 11, 11])
s4 = Student("Max", [8, 9, 10, 9])
s5 = Student("Sofia", [10, 10, 11])

students_group = [s1, s2, s3, s4, s5]

for st in students_group:
    print(f"{st.name} - {st.average():.2f}")

max_avg = max(st.average() for st in students_group)
best_students = [st for st in students_group if st.average() == max_avg]

for best in best_students:
    print(f"Найкращий результат: {best.name} - {best.average():.2f}")


# 4
class Wallet:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print(f"Помилка.")
            return
        self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print(f"Помилка.")
            return
        if amount > self.balance:
            print(f"недостатньо коштів для {amount}")
            return
        self.balance -= amount

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")

w1 = Wallet("Ivan", 1000)
w2 = Wallet("Olha", 700)

w1.deposit(500)
w1.withdraw(300)
w1.withdraw(-2000)
w1.withdraw(2000)

w2.withdraw(200)
w2.deposit(100)
w2.deposit(-50)

w1.info()
w2.info()


# додаткове
filename = "students.txt"

try:
    with open(filename, "w", encoding="utf-8") as file:
        for st in students_group:
            grades_str = ",".join(str(g) for g in st.grades)
            file.write(f"{st.name};{grades_str}\n")
    print(f"Дані збережено у {filename}.")
except OSError as err:
    print(f"Помилка запису у файл {filename}: {err}")

restored_students = []
try:
    with open(filename, "r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line:
                continue
            parts = line.split(";")
            if len(parts) != 2:
                print(f"Рядок {line_num} пропущено: некоректний формат.")
                continue
            name = parts[0].strip()
            raw_grades = [item.strip() for item in parts[1].split(",") if item.strip()]
            restored_student = Student(name)
            for g_str in raw_grades:
                try:
                    grade_val = int(g_str)
                    restored_student.add_grade(grade_val)
                except ValueError:
                    print(f"Рядок {line_num}: оцінка '{g_str}' не є цілим числом.")
            restored_students.append(restored_student)

    print("Відновлені учні з файлу:")
    for st in restored_students:
        print(" ", st)
except FileNotFoundError:
    print(f"Помилка: файл {filename} не знайдено.")