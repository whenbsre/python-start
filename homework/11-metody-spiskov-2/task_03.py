# ДЗ 11, задача 3 «Сколько троек»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
grades = []

for i in range(n):
    grades.append(int(input()))

print("Троек:", grades.count(3))
