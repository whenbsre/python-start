# ДЗ 12, задача 5 «Совпали ли заказы»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
first = []
second = []

for i in range(n):
    first.append(input())

for i in range(n):
    second.append(input())

if first == second:
    print("Заказы совпадают")
else:
    print("Заказы разные")
