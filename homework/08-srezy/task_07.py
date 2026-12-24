# ДЗ 8, задача 7 «Оценка жюри»
# ИИ (Claude): спросил решение задачи, взял код

scores = [int(input()), int(input()), int(input()), int(input()), int(input())]
total = 0

for score in scores[1:-1]:
    total += score

print(f"Итоговая оценка: {total / 3:.2f}")
