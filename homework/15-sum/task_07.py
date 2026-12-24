# ДЗ 15, задача 7 «Дни теплее среднего»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
temperatures = []

for i in range(n):
    temperatures.append(int(input()))

average = sum(temperatures) / n
count = 0

for temperature in temperatures:
    if temperature > average:
        count += 1

print("Дней теплее среднего:", count)
