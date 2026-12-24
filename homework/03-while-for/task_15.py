# ДЗ 3, задача 15 «Исправьте сумму квадратов»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input("Число n: "))
total = 0
for number in range(1, n + 1):
    total += number * number
print("Сумма квадратов:", total)
