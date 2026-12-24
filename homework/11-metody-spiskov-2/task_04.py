# ДЗ 11, задача 4 «Показания по возрастанию»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
values = []

for i in range(n):
    values.append(int(input()))

values.sort()

print(values)
