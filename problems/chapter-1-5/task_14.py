# Задачник, глава 1.5, задача 1.5.14 «Сколько качать фильм»
# ИИ (Claude): спросил решение задачи, взял код

size_gb = float(input("Размер файла, ГБ: "))
speed = float(input("Скорость, Мбит/с: "))

size_mbit = size_gb * 1024 * 8
seconds = size_mbit / speed
minutes = seconds / 60

print(f"Загрузка займёт {minutes:.2f} мин")
