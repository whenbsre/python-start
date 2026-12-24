# ДЗ 14, задача 7 «Пустые позиции на складе»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
amounts = []

for i in range(n):
    amounts.append(int(input()))

found = False

for number, amount in enumerate(amounts, start=1):
    if amount == 0:
        print(number)
        found = True

if not found:
    print("Пустых позиций нет")
