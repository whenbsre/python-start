# ДЗ 12, задача 6 «Вырезать диапазон»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
records = []

for i in range(n):
    records.append(input())

start = int(input())
end = int(input())

del records[start - 1:end]

print(records)
