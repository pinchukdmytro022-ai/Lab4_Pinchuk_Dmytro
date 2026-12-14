import json

# Створення словника з інформацією про людей
people = {
    "Пінчук": ["Дмитро", "Юрійович", 2008],
    "Шевченко": ["Тарас", "Григорович", 1814],
    "Франко": ["Іван", "Якович", 1856],
    "Костенко": ["Ліна", "Василівна", 1930],
    "Українка": ["Леся", "Петрівна", 1871],
    "Сковорода": ["Григорій", "Савич", 1722],
    "Коцюбинський": ["Михайло", "Михайлович", 1864],
    "Стус": ["Василь", "Семенович", 1938],
    "Симоненко": ["Василь", "Андрійович", 1935],
    "Забужко": ["Оксана", "Стефанівна", 1960]
}


# Запис словника у JSON-файл
with open("data.json", "w", encoding="utf-8") as file:
    json.dump(people, file, ensure_ascii=False, indent=4)

print("Дані успішно записано у файл data.json!")


# Читання даних із JSON-файлу
with open("data.json", "r", encoding="utf-8") as file:
    loaded_people = json.load(file)


# Виведення прочитаних даних
print("\nІнформація з JSON-файлу:")

for surname, information in loaded_people.items():
    name = information[0]
    patronymic = information[1]
    birth_year = information[2]

    print(f"{surname} {name} {patronymic}, {birth_year} рік")
