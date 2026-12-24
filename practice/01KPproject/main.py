# posadka = int(input("плата за посадку: "))
# per_km = int(input("плата за 1 км: "))
# dlina = int(input("длина всей поездки: "))

# itog = posadka + per_km * dlina 
# print(f"Стоимость поездки: {itog}")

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


# # Ввод
# balance = int(input("Баланс, руб.: "))
# price = int(input("Цена, руб.: "))

# # Выбор
# if balance >= price:
#     balance -= price
#     print("Покупка оплачена")
#     print("Остаток:", balance, "руб.")
# else:
#     shortage = price - balance
#     print("Недостаточно средств")
#     print("Не хватает:", shortage, "руб.")



# # Ввод
# hours = int(input("Часов стоянки: "))

# # Выбор цены часа
# if hours <= 1:
#     rate = 0
# elif hours <= 3:
#     rate = 100
# else:
#     rate = 150

# # Расчёт
# cost = hours * rate

# # Вывод
# print("Цена часа:", rate, "руб.")
# print("К оплате:", cost, "руб.")



# # Ввод
# age = int(input("Возраст: "))

# # Выбор
# if age < 0 or age > 120:
#     print("Ошибка ввода")
# elif age < 18:
#     print("Детский билет: 300 руб.")
# elif age < 65:
#     print("Взрослый билет: 600 руб.")
# else:
#     print("Льготный билет: 400 руб.")

# a = int(input("Введите число:"))

# if  a% 2 == 0:
#    print("Число четное")
# else:
#     print("число нечетное" )

# popolnenie = int(input("Пополнение:"))
# if popolnenie > 0:
#     print("Пополнение")
# elif popolnenie == 0:
#     print("без изменений")
# else:
#     print("списание") 

# tovar1 = int(input("цена в первом магазине:"))
# tovar2 = int(input("цена во втором магазине"))
# if tovar1 > tovar2:
#     print("Во втором дешевле")
# elif tovar1< tovar2:
#     print("В первом дешевле")
# else:
#     print("Цены одинаковые")

# a = int(input("введите час:"))
# if a == 24:
#     a=0
# if a < 0 or a > 23:
#     print("нет такого часа")
# elif a >= 0 and a<= 5:
#     print("ночь") 
# elif a >= 6 and a<= 11:  
#     print("утро")
# elif a >= 12 and a<= 17:
#     print("день")
# elif a >= 18 and a<= 23:
#     print("вечер")
