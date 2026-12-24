# ДЗ 3, задача 10 «Сумма покупок»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input("Число покупок: "))
total = 0

for i in range(n):
    total += int(input("Цена покупки, руб.: "))

print(f"Итого: {total} руб.")
