# ДЗ 3, задача 5 «Три попытки ввода PIN»


attempt = 1

while attempt <= 3:
    pin = input("PIN-код: ")
    if pin == "4821":
        print("Доступ разрешён")
        break
    attempt += 1
else:
    print("Карта заблокирована")
