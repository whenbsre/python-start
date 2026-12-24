# Задачник, глава 1.5, задача 1.5.7 «Поездка на машине»
# ИИ (Claude): спросил решение задачи, взял код

distance = int(input("Расстояние, км: "))
consumption = float(input("Расход, л на 100 км: "))
price = float(input("Цена литра, руб.: "))

liters = distance / 100 * consumption
cost = liters * price

print(f"Топлива: {liters:.2f} л")
print(f"Стоимость: {cost:.2f} руб.")
