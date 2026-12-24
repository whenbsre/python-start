# ДЗ 15, задача 4 «Отличные оценки»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
checks = []

for i in range(n):
    checks.append(int(input()) == 5)

print("Пятёрок:", sum(checks))
