# ДЗ 1, задача 3 «Аттракцион»
# ИИ (Claude): спросил решение задачи, взял код

height = int(input("Рост, см: "))
age = int(input("Возраст: "))
with_adult = input("Со взрослым (да/нет): ") == "да"

allowed = height >= 120 and (age >= 10 or with_adult)

print("Можно на аттракцион:", allowed)
