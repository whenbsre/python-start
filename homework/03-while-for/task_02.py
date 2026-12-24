# ДЗ 3, задача 2 «Шаги за неделю»
# ИИ (Claude): спросил решение задачи, взял код

total = 0
steps = int(input("Шаги за день (0 — конец): "))

while steps != 0:
    total += steps
    steps = int(input("Шаги за день (0 — конец): "))

print("Всего шагов:", total)
