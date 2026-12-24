# ДЗ 16, задача 6 «Закончившиеся позиции»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
count = 0

for i in range(n):
    amount = int(input())
    if not amount:
        count += 1

print("Закончилось позиций:", count)
