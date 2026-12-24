# Задачник, глава 1.1, задача 1.1.9 «Смета на покраску»
#
# Для ремонта покупают несколько банок краски и несколько кистей. Известны цены и количество.
# Выведите стоимость краски, стоимость кистей и общую сумму.
#
# Пример 1
# Данные:
#   paint_price = 890
#   cans = 3
#   brush_price = 250
#   brushes = 2
# Вывод:
#   Краска: 2670 руб.
#   Кисти: 500 руб.
#   Всего: 3170 руб.
#
# Пример 2
# Данные:
#   paint_price = 1200
#   cans = 1
#   brush_price = 180
#   brushes = 4
# Вывод:
#   Краска: 1200 руб.
#   Кисти: 720 руб.
#   Всего: 1920 руб.
#
# ИИ (Claude): спросил решение задачи, взял код

# Решение
paint_price = 890
cans = 3
brush_price = 250
brushes = 2

paint_cost = paint_price * cans
brush_cost = brush_price * brushes
total = paint_cost + brush_cost

print(f"Краска: {paint_cost} руб.")
print(f"Кисти: {brush_cost} руб.")
print(f"Всего: {total} руб.")
