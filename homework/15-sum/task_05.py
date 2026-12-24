# ДЗ 15, задача 5 «Вес багажа»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
weights = []

for i in range(n):
    weights.append(float(input()))

print(f"Общий вес: {sum(weights):.2f} кг")
