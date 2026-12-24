# ДЗ 1, задача 2 «Льготный билет»
# ИИ (Claude): спросил решение задачи, взял код

age = int(input("Возраст: "))

discount = age < 18 or age >= 65

print("Льготный билет:", discount)
print("Полный билет:", not discount)
