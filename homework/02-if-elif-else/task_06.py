# ДЗ 2, задача 6 «Кешбэк по категории»
# ИИ (Claude): спросил решение задачи, взял код

category = input("Категория: ")
amount = float(input("Сумма покупки, руб.: "))

if category == "азс":
    percent = 5
elif category == "аптека":
    percent = 3
elif category == "супермаркет":
    percent = 1
else:
    percent = 0

cashback = amount * percent / 100
print(f"Кешбэк: {cashback:.2f} руб.")
