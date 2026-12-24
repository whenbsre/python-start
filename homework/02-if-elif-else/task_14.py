# ДЗ 2, задача 14 «Оценка за практическую работу»
# ИИ (Claude): спросил решение задачи, взял код

in_time = input("Сдана в срок (да/нет): ")
points = int(input("Баллы: "))

if 0 <= points <= 10:
    if points < 5:
        print("Работа не зачтена")
    elif in_time == "да":
        if points >= 9:
            print("Оценка: 5")
        elif points >= 7:
            print("Оценка: 4")
        else:
            print("Оценка: 3")
    else:
        print("Оценка: 3")
else:
    print("Ошибка ввода")
