# ДЗ 10, задача 7 «Два филиала»
# ИИ (Claude): спросил решение задачи, взял код

first = []
n = int(input())
for i in range(n):
    first.append(int(input()))

second = []
m = int(input())
for i in range(m):
    second.append(int(input()))

first.extend(second)

print(first)
print("Всего:", len(first))
