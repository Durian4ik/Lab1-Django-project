# Данные о студентах группы
groupmates = [
    {
        "name": "Александр",
        "surname": "Бакашкин",
        "exams": ["ППСУБДЗ", "АИС", "БД"],
        "marks": [2, 4, 4]
    },
    {
        "name": "Адам",
        "surname": "Оздоев",
        "exams": ["ППСУБДЗ", "АИС", "БД"],
        "marks": [4, 5, 2]
    },
    {
        "name": "Степан",
        "surname": "Калина",
        "exams": ["ППСУБДЗ", "АИС", "БД"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Жанна",
        "surname": "Микроволновка",
        "exams": ["ППСУБДЗ", "АИС", "БД"],
        "marks": [5, 4, 5]
    },
    {
        "name": "Дмитрий",
        "surname": "Буханка",
        "exams": ["ППСУБДЗ", "АИС", "БД"],
        "marks": [3, 4, 3]
    }
]


def average(marks):
    return sum(marks) / len(marks)


def filter_students(students, min_avg):
    filtered = []
    for student in students:
        avg = average(student["marks"])
        if avg >= min_avg:
            filtered.append(student)
    return filtered


def print_students(students):
    print(u"Имя".ljust(15),
          u"Фамилия".ljust(15),
          u"Экзамены".ljust(30),
          u"Оценки".ljust(20),
          u"Ср.балл".ljust(10))

    for student in students:
        avg = average(student["marks"])
        print(student["name"].ljust(15),
              student["surname"].ljust(15),
              str(student["exams"]).ljust(30),
              str(student["marks"]).ljust(20),
              str(round(avg, 2)).ljust(10))


if __name__ == "__main__":
    print("Список всех студентов:")
    print_students(groupmates)

    min_avg = float(input("\nВведи мин avg: "))
    filtered_students = filter_students(groupmates, min_avg)

    print(f"\nСтуденты со средним баллом >= {min_avg}:")
    print_students(filtered_students)

