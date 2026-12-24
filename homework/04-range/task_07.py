# ДЗ 4, задача 7 «Прирост по дням»
# ИИ (Claude): спросил решение задачи, взял код

a = int(input())
d = int(input())
n = int(input())
total = 0

for km in range(a, a + n * d, d):
    total += km

print(f"Всего: {total} км")
