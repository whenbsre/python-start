# ДЗ 3, задача 11 «Дорогие товары»
# ИИ (Claude): спросил решение задачи, взял код

prices = [120, 80, 450, 45, 990, 300]
limit = int(input("Порог цены, руб.: "))
count = 0

for price in prices:
    if price > limit:
        count += 1

print("Дороже порога:", count)
