# ДЗ 11, задача 1 «Последний ответ»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
answers = []

for i in range(n):
    answers.append(input())

last = answers.pop()

print("Убран:", last)
print(answers)
