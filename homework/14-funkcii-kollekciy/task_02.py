# ДЗ 14, задача 2 «Журнал в обратном порядке»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
records = []

for i in range(n):
    records.append(input())

for record in reversed(records):
    print(record)
