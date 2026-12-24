# ДЗ 11, задача 6 «Позиция товара»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
products = []

for i in range(n):
    products.append(input())

target = input()

print("Позиция:", products.index(target) + 1)
