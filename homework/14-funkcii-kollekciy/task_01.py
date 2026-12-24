# ДЗ 14, задача 1 «Очередь в кассу»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
names = []

for i in range(n):
    names.append(input())

for number, name in enumerate(names, start=1):
    print(f"{number}. {name}")
