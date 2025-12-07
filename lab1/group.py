
groupmates = [
    {
        "name": "Иван",
        "surname": "Иванов",
        "exams": ["Информатика", "История", "Математика"],
        "marks": [4, 4, 5]
    },
    {
        "name": "Иван",
        "surname": "Петров",
        "exams": ["История", "Русский", "Обществознание"],
        "marks": [4, 4, 4]
    },
    {
        "name": "Дмитрий",
        "surname": "Федеренко",
        "exams": ["Философия", "Информационные Системы", "Математика"],
        "marks": [5, 5, 5]
    },
    {
        "name": "Мария",
        "surname": "Захарова",
        "exams": ["Математика", "Физика", "Информатика"],
        "marks": [3, 3, 3]
    },
    {
        "name": "Инна",
        "surname": "Кузнецова",
        "exams": ["История", "Социология", "Право"],
        "marks": [3, 4, 5]
    },
    {
        "name": "Дмитрий",
        "surname": "Андреев",
        "exams": ["Информатика", "Философия", "Социология"],
        "marks": [2, 3, 3]
    },
    {
        "name": "Ольга",
        "surname": "Захарова",
        "exams": ["Философия", "История", "Право"],
        "marks": [2, 2, 2]
    }
]

def print_students(students):
    print("Имя".ljust(15), "Фамилия".ljust(12), "Экзамены".ljust(35), "Оценки".ljust(20), "Средний балл")
    for student in students:
        avg_mark = sum(student["marks"]) / len(student["marks"])
        print(student["name"].ljust(15),
              student["surname"].ljust(12),
              str(student["exams"]).ljust(35),
              str(student["marks"]).ljust(20),
              f"{avg_mark:.2f}")

def filter_students_by_avg(students, target_avg):
    """Фильтрует студентов, у которых средний балл == target_avg"""
    filtered_students = []
    for student in students:
        avg_mark = sum(student["marks"]) / len(student["marks"])
        # Используем округление для сравнения, чтобы избежать проблем с float
        if round(avg_mark, 2) == target_avg:
            filtered_students.append(student)
    return filtered_students

if __name__ == "__main__":
    print("Список всех студентов:")
    print_students(groupmates)

    try:
        threshold = float(input("\nВведите средний балл для фильтрации: "))
        filtered = filter_students_by_avg(groupmates, threshold)

        print(f"\nСтуденты со средним баллом = {threshold}:")
        if filtered:
            print_students(filtered)
        else:
            print("Нет студентов, удовлетворяющих условию.")
    except ValueError:
        print("Ошибка: введите число.")
