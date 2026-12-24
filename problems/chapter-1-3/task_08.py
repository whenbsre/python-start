# Задачник, глава 1.3, задача 1.3.8 «Дневной отчёт интернет-магазина»
# ИИ (Claude): спросил решение задачи, взял код

visitors = 120
orders = 18

conversion = orders / visitors * 100

print("Отчёт за день")
print()
print(f"Посетителей: {visitors}")
print(f"Заказов: {orders}")
print(f"Конверсия: {conversion:.2f}%")
