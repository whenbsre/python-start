# ДЗ 15, задача 1 «Сумма покупок»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
prices = []

for i in range(n):
    prices.append(int(input()))

print("Итого:", sum(prices))
