# ДЗ 6, задача 5 «Сумма на чётных позициях»
# ИИ (Claude): спросил решение задачи, взял код

revenue = [int(input()), int(input()), int(input()),
           int(input()), int(input()), int(input())]
total = 0

for i in range(len(revenue)):
    if i % 2 == 0:
        total += revenue[i]

print("Сумма:", total)
