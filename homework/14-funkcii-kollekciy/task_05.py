# ДЗ 14, задача 5 «Все заказы оплачены»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
paid = []

for i in range(n):
    paid.append(input() == "да")

if n == 0:
    print("Заказов нет")
elif all(paid):
    print("Все оплачены")
else:
    print("Есть неоплаченные")
