# ДЗ 2, задача 4 «Интервал доставки»
# ИИ (Claude): спросил решение задачи, взял код

start = int(input("Начало интервала, ч: "))
end = int(input("Конец интервала, ч: "))
arrival = int(input("Курьер приехал, ч: "))

if start <= arrival <= end:
    print("Вовремя")
elif arrival < start:
    print("Раньше интервала")
else:
    print(f"Опоздание на {arrival - end} ч")
