# ДЗ 4, задача 5 «Кратные трём»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
total = 0

for number in range(3, n + 1, 3):
    total += number

print("Сумма:", total)
