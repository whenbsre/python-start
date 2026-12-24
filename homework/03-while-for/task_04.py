# ДЗ 3, задача 4 «Сумма цифр числа»


number = int(input("Номер заказа: "))
total = 0

while number > 0:
    total += number % 10
    number //= 10

print("Сумма цифр:", total)
