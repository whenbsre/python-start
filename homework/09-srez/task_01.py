# ДЗ 9, задача 1 «Дата без разделителей»
# ИИ (Claude): спросил решение задачи, взял код

date = input()

year = slice(0, 4)
month = slice(4, 6)
day = slice(6, 8)

print(f"{date[day]}.{date[month]}.{date[year]}")
