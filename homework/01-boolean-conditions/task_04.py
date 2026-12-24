# ДЗ 1, задача 4 «Отправка заказа»
# ИИ (Claude): спросил решение задачи, взял код

paid = input("Заказ оплачен (да/нет): ") == "да"
in_stock = input("Товар есть (да/нет): ") == "да"
has_address = input("Адрес указан (да/нет): ") == "да"

print("Можно отправлять:", paid and in_stock and has_address)
print("Позвонить покупателю:", paid and not has_address)
