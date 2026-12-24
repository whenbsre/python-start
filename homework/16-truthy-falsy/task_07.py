# ДЗ 16, задача 7 «Первый ответ в анкете»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
answers = []

for i in range(n):
    answers.append(input())

for number, answer in enumerate(answers, start=1):
    if answer:
        print(f"Первый ответ: №{number}, {answer}")
        break
else:
    print("Все ответы пустые")
