# ДЗ 11, задача 7 «Три лучших результата»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
results = []

for i in range(n):
    results.append(int(input()))

best = sorted(results, reverse=True)

print("Лучшие:", best[:3])
print("Исходный:", results)
