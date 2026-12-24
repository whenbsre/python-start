# ДЗ 3, задача 14 «Минимум и среднее»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input("Число показаний: "))

first = int(input("Показание, °C: "))
minimum = first
total = first

for i in range(n - 1):
    value = int(input("Показание, °C: "))
    total += value
    if value < minimum:
        minimum = value

print("Минимум:", minimum)
print(f"Среднее: {total / n:.2f}")
