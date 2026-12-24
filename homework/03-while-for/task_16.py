# ДЗ 3, задача 16 «Совершенное число»
# ИИ (Claude): спросил решение задачи, взял код

number = int(input("Натуральное число: "))
total = 0

for divisor in range(1, number):
    if number % divisor == 0:
        total += divisor

if total == number:
    print("Совершенное")
else:
    print("Не совершенное")
