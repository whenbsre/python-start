# ДЗ 5, задача 7 «Самый холодный день»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())

minimum = int(input())
min_day = 1

for day in range(2, n + 1):
    temperature = int(input())
    if temperature < minimum:
        minimum = temperature
        min_day = day

print(f"Холоднее всего: {minimum} (день {min_day})")
