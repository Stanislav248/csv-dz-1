import csv
import os

FILE_NAME = "students.csv"
FIELDS = ["name", "grade"]
HIGH_GRADE = 10 


def load_students():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, newline="", encoding="utf-8") as f:
        return [{"name": row["name"], "grade": float(row["grade"])} for row in csv.DictReader(f)]


def save_students(students):
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(students)


def fmt(grade):
    """12.0 -> '12', 10.5 -> '10.5'"""
    return f"{grade:g}"


def print_students(students):
    if not students:
        print("Нічого не знайдено.")
        return
    print(f"{'№':<4}{'Ім`я':<25}{'Оцінка':>8}")
    print("-" * 37)
    for i, s in enumerate(students, 1):
        print(f"{i:<4}{s['name']:<25}{fmt(s['grade']):>8}")


def add_student(students):
    name = input("Ім'я студента: ").strip()
    if not name:
        print("Ім'я не може бути порожнім.")
        return
    try:
        grade = float(input("Оцінка (1-12): ").replace(",", "."))
    except ValueError:
        print("Оцінка має бути числом.")
        return
    if not 1 <= grade <= 12:
        print("Оцінка має бути від 1 до 12.")
        return
    students.append({"name": name, "grade": grade})
    save_students(students)
    print("Студента додано.")


def search_students(students):
    query = input("Введіть ім'я (або його частину): ").strip().lower()
    print_students([s for s in students if query in s["name"].lower()])


def show_top_students(students):
    top = [s for s in students if s["grade"] >= HIGH_GRADE]
    print(f"Студенти з оцінкою {HIGH_GRADE} і вище:")
    print_students(top)


def show_average(students):
    if not students:
        print("Список порожній, середню обчислити неможливо.")
        return
    avg = sum(s["grade"] for s in students) / len(students)
    print(f"Середня оцінка: {avg:.2f}")


def delete_student(students):
    query = input("Ім'я студента для видалення: ").strip().lower()
    matches = [s for s in students if query in s["name"].lower()]
    if not matches:
        print("Студента не знайдено.")
        return
    if len(matches) > 1:
        print_students(matches)
        try:
            choice = int(input("Введіть номер студента для видалення: "))
            target = matches[choice - 1]
        except (ValueError, IndexError):
            print("Невірний номер.")
            return
    else:
        target = matches[0]
    students.remove(target)
    save_students(students)
    print(f"Студента {target['name']} видалено.")


MENU = """
===== Студенти =====
1) Додати студента
2) Переглянути всіх студентів
3) Пошук за ім'ям
4) Студенти з високими оцінками
5) Середня оцінка
6) Видалити студента
0) Вихід"""


def main():
    students = load_students()
    actions = {
        "1": add_student,
        "2": print_students,
        "3": search_students,
        "4": show_top_students,
        "5": show_average,
        "6": delete_student,
    }
    while True:
        print(MENU)
        choice = input("Ваш вибір: ").strip()
        if choice == "0":
            print("До побачення!")
            break
        action = actions.get(choice)
        if action is None:
            print("Невірний пункт меню.")
        else:
            action(students)


if __name__ == "__main__":
    main()
