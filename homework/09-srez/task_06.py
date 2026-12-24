# ДЗ 9, задача 6 «Каждый второй день»
# ИИ (Claude): спросил решение задачи, взял код

week = input()

every_second = slice(None, None, 2)
backwards = slice(None, None, -1)

print("Через день:", week[every_second])
print("С конца:", week[backwards])
