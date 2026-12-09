# 1
try:
    a = float(input("A: "))
    b = float(input("B: "))
    op = input("Операція (+, -, *, /): ").strip()

    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        result = a / b
    else:
        print("Помилка: невідома операція.")
        result = None

    if result is not None:
        print("Результат:", result)
except ValueError:
    print("Помилка: потрібно ввести коректні числа.")
except ZeroDivisionError:
    print("Помилка: на нуль ділити не можна.")


# 2
def input_grade():
    while True:
        try:
            grade = int(input("Оцінка (1..12): "))
            if grade < 1 or grade > 12:
                raise ValueError("оцінка повинна бути від 1 до 12.")
            return grade
        except ValueError as err:
            if str(err) == "оцінка повинна бути від 1 до 12.":
                print("Помилка:", err)
            else:
                print("Помилка: потрібно ввести ціле число.")

valid_grade = input_grade()
print("Прийнято:", valid_grade)


#3
students_list = ["Коваленко Анна", "Мельник Іван", "Шевченко Марія", "Бондар Назар"]
subjects_grades = {
    "математика": 10,
    "фізика": 9,
    "інформатика": 12,
    "англійська": 11,
}

choice = input("1 - учень за індексом, 2 - предмет: ").strip()

if choice == "1":
    try:
        idx = int(input("Індекс: "))
        print("Учень:", students_list[idx])
    except ValueError:
        print("Помилка: індекс повинен бути цілим числом.")
    except IndexError:
        print("Помилка: учня з таким індексом немає.")
elif choice == "2":
    subject = input("Назва предмета: ").strip().lower()
    try:
        print("Оцінка:", subjects_grades[subject])
    except KeyError:
        print("Помилка: предмет не знайдено в словнику.")
else:
    print("Помилка: невідомий пункт меню (оберіть 1 або 2).")


#4
input_filename = "students.txt"
output_filename = "report.txt"
errors_filename = "errors.txt"

valid_records = []
error_records = []
skipped_count = 0

try:
    with open(input_filename, "r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line:
                continue

            if ";" not in line:
                skipped_count += 1
                reason = "відсутній роздільник ';'"
                print(f"Рядок {line_num} пропущено: {reason}.")
                error_records.append(f"{line_num}; {reason}; {line}")
                continue

            parts = line.split(";")
            if len(parts) != 2:
                skipped_count += 1
                reason = "неправильна кількість полів"
                print(f"Рядок {line_num} пропущено: {reason}.")
                error_records.append(f"{line_num}; {reason}; {line}")
                continue

            name, score_str = parts[0].strip(), parts[1].strip()
            if not name:
                skipped_count += 1
                reason = "порожнє ім'я учня"
                print(f"Рядок {line_num} пропущено: {reason}.")
                error_records.append(f"{line_num}; {reason}; {line}")
                continue

            try:
                score = int(score_str)
                if score < 0 or score > 100:
                    raise ValueError("бал поза діапазоном 0..100")
            except ValueError as err:
                skipped_count += 1
                if str(err) == "бал поза діапазоном 0..100":
                    reason = "бал поза діапазоном"
                else:
                    reason = "бал не є числом"
                print(f"Рядок {line_num} пропущено: {reason}.")
                error_records.append(f"{line_num}; {reason}; {line}")
                continue

            valid_records.append((name, score))

    valid_records.sort(key=lambda item: item[1], reverse=True)

    with open(output_filename, "w", encoding="utf-8") as out_file:
        for name, score in valid_records:
            out_file.write(f"{name};{score}\n")

    with open(errors_filename, "w", encoding="utf-8") as err_file:
        for err_line in error_records:
            err_file.write(err_line + "\n")

    print(f"Правильних записів: {len(valid_records)}")
    print(f"Пропущено: {skipped_count}")
    print(f"Створено {output_filename} та {errors_filename}")

except FileNotFoundError:
    print(f"Помилка: файл {input_filename} не знайдено.")