# ДЗ 12, задача 3 «Время в обратном порядке»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
times = []

for i in range(n):
    times.append(int(input()))

times.reverse()

print(times)
