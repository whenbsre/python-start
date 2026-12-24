# ДЗ 10, задача 1 «Список покупок»
# ИИ (Claude): спросил решение задачи, взял код

products = []
product = input()

while product != "хватит":
    products.append(product)
    product = input()

print(products)
print("Товаров:", len(products))
