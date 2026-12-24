# ДЗ 3, задача 16 «Совершенное число»


number = int(input("Натуральное число: "))
total = 0

for divisor in range(1, number):
    if number % divisor == 0:
        total += divisor

if total == number:
    print("Совершенное")
else:
    print("Не совершенное")
