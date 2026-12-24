# Задачник, глава 1.6, задача 1.6.14 «Одновременно или по очереди»
# ИИ (Claude): спросил решение задачи, взял код

x = int(input("x: "))
y = int(input("y: "))
old_x, old_y = x, y

x, y = y, x + y
print("Одновременно:", x, y)

x, y = old_x, old_y
x = y
y = x + y
print("По очереди:", x, y)
