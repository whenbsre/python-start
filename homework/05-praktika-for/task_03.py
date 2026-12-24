# ДЗ 5, задача 3 «Отличные оценки»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
count = 0

for i in range(n):
    grade = int(input())
    if grade == 5:
        count += 1

print("Пятёрок:", count)
