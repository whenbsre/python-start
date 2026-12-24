# ДЗ 2, задача 13 «Отпуск сотрудника»
# ИИ (Claude): спросил решение задачи, взял код

months = int(input("Отработано месяцев: "))
days = int(input("Дней отпуска: "))

if months < 6:
    print("Отпуск пока недоступен")
else:
    available = months * 28 // 12
    print("Доступно дней:", available)
    if days <= available:
        print("Отпуск согласован")
    else:
        print("Не хватает дней:", days - available)
