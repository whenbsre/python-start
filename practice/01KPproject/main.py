# boarding = int(input("Посадка, руб.: "))
# per_km = int(input("Цена 1 км, руб.: "))
# distance = int(input("Расстояние, км: "))
# cost = boarding + per_km * distance
# print("Стоимость поездки:", cost, "руб.")



# text = input("Число: ")
# number = int(text)
# print(type(text))
# print(type(number))
# print("Цифр:", len(text))
# print("Число × 2:", number * 2)
# print("Строка × 2:", text * 2)




# name = input("Товар: ")
# price = int(input("Цена, руб.: "))
# count = int(input("Количество: "))
# total = price * count
# print(f"{name}: {count} шт. по {price} руб. = {total} руб.")



# domain = input("Домен: ")
# section = input("Раздел: ")
# page = input("Страница: ")
# print("https:/", domain, section, page, sep="/")
# print("Вы здесь:", end=" ")
# print(section, page, sep=" > ")



# distance = int(input("Расстояние, км: "))
# per_100 = int(input("Расход на 100 км, л: "))
# price = int(input("Цена литра, руб.: "))
# liters = distance * per_100 / 100
# cost = liters * price
# print("Понадобится литров:", liters)
# print("Стоимость бензина:", cost, "руб.")




# before = int(input("Позавчера: "))
# yesterday = int(input("Вчера: "))
# today = int(input("Сегодня: "))
# print("Прирост вчера:", yesterday - before)
# before, yesterday = yesterday, today
# print("Прирост сегодня:", yesterday - before)



# balance = int(input("Баланс, руб.: "))
# amount = int(input("Снять, руб.: "))
# limit = int(input("Дневной лимит, руб.: "))
# enough = amount <= balance
# in_limit = amount <= limit
# balance -= amount
# print("Денег хватает:", enough)
# print("Лимит не превышен:", in_limit)
# print("Баланс после снятия:", balance)




# price = 1499.9
# discount = 12
# saving = price * discount / 100
# new_price = price - saving
# print(f"Цена по карте: {new_price:.2f} руб.")
# print("Экономия, руб.:", round(saving,3))