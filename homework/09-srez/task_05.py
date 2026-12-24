# ДЗ 9, задача 5 «Номер поезда и вагона»
# ИИ (Claude): спросил решение задачи, взял код

ticket = input()

train = slice(0, 4)
car_class = slice(4, 5)
car = slice(5, 7)
seat = slice(7, 8)

print(f"Поезд {ticket[train]}, вагон {ticket[car]}, класс {ticket[car_class]}, место {ticket[seat]}")
