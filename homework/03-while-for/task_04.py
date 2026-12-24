# ДЗ 3, задача 4 «Сумма цифр числа»
# ИИ (Claude): спросил решение задачи, взял код

number = int(input("Номер заказа: "))
total = 0

while number > 0:
    total += number % 10
    number //= 10

print("Сумма цифр:", total)
