# ДЗ 9, задача 2 «Артикул товара»
# ИИ (Claude): спросил решение задачи, взял код

code = input()

kind = slice(0, 2)
number = slice(3, 7)
color = slice(8, 11)

print("Вид:", code[kind])
print("Номер:", code[number])
print("Цвет:", code[color])
