# ДЗ 5, задача 5 «Чётные заказы»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
total = 0

for i in range(n):
    amount = int(input())
    if amount % 2 == 0:
        total += amount

print("Сумма чётных:", total)
