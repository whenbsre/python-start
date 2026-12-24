# ДЗ 12, задача 1 «Праздничный день»
# ИИ (Claude): спросил решение задачи, взял код

holidays = [1, 2, 3, 4, 5, 6, 7, 8]
day = int(input())

if day in holidays:
    print("Праздник")
else:
    print("Рабочий день")
