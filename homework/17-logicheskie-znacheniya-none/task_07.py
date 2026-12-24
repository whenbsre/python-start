# ДЗ 17, задача 7 «Срочный заказ в начале»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
marks = []

for i in range(n):
    marks.append(input())

if marks and marks[0] == "срочно":
    print("Начать со срочного")
else:
    print("Обычная очередь")
