# ДЗ 6, задача 1 «Бонус к баллам»
# ИИ (Claude): спросил решение задачи, взял код

scores = [int(input()), int(input()), int(input()), int(input())]

for i in range(len(scores)):
    scores[i] += 5

print(scores)
