# ДЗ 12, задача 4 «Убрать последнюю покупку»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
products = []

for i in range(n):
    products.append(input())

del products[-1]

print(products)
