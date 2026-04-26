from database import Database

db = Database()

# CREATE - добавляем студента
new_id = db.create(
    "students",
    {
        "last_name": "Мигда",
        "first_name": "Данил",
        "middle_name": "Тестович",
        "birth_date": "2007-01-01",
        "class_id": 1,
        "parent_phone": "+7-900-000-00-00",
        "parent_email": "test@mail.ru",
        "enrollment_date": "2026-01-01",
    },
)
print("Добавлен студент с id:", new_id)

# READ - читаем добавленного студента
rows = db.read("students", f"id = {new_id}")
print("Прочитана запись:", rows[0])

# UPDATE - обновляем email
db.update("students", {"parent_email": "new@mail.ru"}, f"id = {new_id}")
print("Email обновлён")

# READ - проверяем обновление
rows = db.read("students", f"id = {new_id}")
print("После обновления:", rows[0])

# DELETE - удаляем запись
db.delete("students", f"id = {new_id}")
print("Запись удалена")

db.close()
