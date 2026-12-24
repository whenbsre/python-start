# ДЗ 6, задача 7 «Повторные запросы»
# ИИ (Claude): спросил решение задачи, взял код

requests = [int(input()), int(input()), int(input()),
            int(input()), int(input()), int(input())]
count = 0

for i in range(len(requests) - 1):
    if requests[i] == requests[i + 1]:
        count += 1

print("Повторов подряд:", count)
