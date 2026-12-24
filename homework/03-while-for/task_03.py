# ДЗ 3, задача 3 «Сколько цифр»
# ИИ (Claude): спросил решение задачи, взял код

number = int(input("Натуральное число: "))
count = 0

while number > 0:
    number //= 10
    count += 1

print("Цифр:", count)
