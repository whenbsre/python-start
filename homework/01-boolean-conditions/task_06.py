# ДЗ 1, задача 6 «Исправьте проверку»
# ИИ (Claude): спросил решение задачи, взял код

age = int(input("Возраст: "))
answer = input("Опыт работы есть (да/нет): ")
has_experience = answer == "да"
fits = age >= 18 and age <= 65 and has_experience
print("Подходит:", fits)
