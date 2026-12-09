# 1
print("=== Приклад 1 ===")
class StudentExample1:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

student = StudentExample1("Anna", [10, 11, 12])
print(student.name)
print(student.grades)


# 2
print("\n=== Приклад 2 ===")
class StudentExample2:
    def __init__(self, name):
        self.name = name
        self.grades = []

student1 = StudentExample2("Anna")
student2 = StudentExample2("Ivan")
print(student1.name)
print(student2.name)


# 3
print("\n=== Приклад 3 ===")
class StudentExample3:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print("Оцінка повинна бути від 1 до 12.")

student = StudentExample3("Anna")
student.add_grade(11)
student.add_grade(15)
print(student.grades)


# 4-
print("\n=== Приклад 4 ===")
class StudentExample4:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        if len(self.grades) == 0:
            return 0
        return sum(self.grades) / len(self.grades)

student = StudentExample4("Anna", [10, 11, 12])
print(student.average())


#5 
print("\n=== Приклад 5 ===")
class StudentExample5:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def info(self):
        print("ПІБ:", self.name)
        print("Оцінки:", self.grades)
        print("Середній:", round(self.average(), 2))

student = StudentExample5("Ivan Petrenko", [8, 10, 11])
student.info()


# 6
print("\n=== Приклад 6 ===")
class StudentExample6:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def __str__(self):
        return f"{self.name}: {self.grades}"

student = StudentExample6("Olha", [12, 11, 12])
print(student)


# 7
print("\n=== Приклад 7 ===")
students = [
    StudentExample6("Anna", [10, 11, 12]),
    StudentExample6("Ivan", [8, 9, 10]),
    StudentExample6("Olha", [12, 12, 11]),
]
print("Кількість учнів:", len(students))


# 8
print("\n=== Приклад 8 ===")
for st in students:
    print(st.name)
    print(st.grades)


# 9
print("\n=== Приклад 9 ===")
class StudentWithAvg:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

group = [
    StudentWithAvg("Anna", [10, 11, 12]),
    StudentWithAvg("Ivan", [8, 9, 10]),
    StudentWithAvg("Olha", [12, 12, 11]),
]
best_student = group[0]
for st in group:
    if st.average() > best_student.average():
        best_student = st

print("Найкращий учень:", best_student.name)
print("Середній:", round(best_student.average(), 2))


# 10
print("\n=== Приклад 10 ===")
class ProductExample10:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

product = ProductExample10("Keyboard", 1200, 3)
print(product.name)
print(product.price)
print(product.quantity)


#11
print("\n=== Приклад 11 ===")
class ProductExample11:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_cost(self):
        return self.price * self.quantity

product = ProductExample11("Mouse", 650, 4)
print("Загальна вартість:", product.total_cost())


#12
print("\n=== Приклад 12 ===")
product_dict = {
    "name": "Monitor",
    "price": 7000,
    "quantity": 2,
}
dict_total = product_dict["price"] * product_dict["quantity"]

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_cost(self):
        return self.price * self.quantity

prod = Product("Monitor", 7000, 2)
print("Словник:", dict_total)
print("Об'єкт:", prod.total_cost())