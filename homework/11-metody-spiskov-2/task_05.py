# ДЗ 11, задача 5 «Очистка корзины»
# ИИ (Claude): спросил решение задачи, взял код

cart = []
product = input()

while product != "конец":
    cart.append(product)
    product = input()

print(cart)
cart.clear()
print(cart)
