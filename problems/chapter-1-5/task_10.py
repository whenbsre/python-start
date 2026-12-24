# Задачник, глава 1.5, задача 1.5.10 «Стоимость поездки на такси»
# ИИ (Claude): спросил решение задачи, взял код

start_price = float(input("Посадка, руб.: "))
km_price = float(input("Цена за км, руб.: "))
distance = float(input("Длина поездки, км: "))

total = start_price + km_price * distance

print(f"Поездка: {total:.2f} руб.")
