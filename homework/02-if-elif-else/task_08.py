# ДЗ 2, задача 8 «Превышение скорости в каршеринге»
# ИИ (Claude): спросил решение задачи, взял код

limit = int(input("Разрешённая скорость, км/ч: "))
speed = int(input("Фактическая скорость, км/ч: "))

excess = speed - limit

if excess <= 20:
    fine = 0
elif excess <= 40:
    fine = 750
elif excess <= 60:
    fine = 1500
elif excess <= 80:
    fine = 2500
else:
    fine = 5000

print(f"Штраф: {fine} руб.")
