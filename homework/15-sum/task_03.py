# ДЗ 15, задача 3 «Баланс карты»
# ИИ (Claude): спросил решение задачи, взял код

balance = int(input())
n = int(input())
operations = []

for i in range(n):
    operations.append(int(input()))

print("Баланс:", sum(operations, balance))
