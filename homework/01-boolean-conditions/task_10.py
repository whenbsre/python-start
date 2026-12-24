# ДЗ 1, задача 10 «Допуск к экзамену»
# ИИ (Claude): спросил решение задачи, взял код

attendance = int(input("Посещаемость, %: "))
labs = int(input("Сдано лабораторных: "))
debt = int(input("Долг по оплате, руб.: "))

attendance_ok = attendance >= 75
labs_ok = labs >= 8
no_debt = debt == 0

print("Посещаемость:", attendance_ok)
print("Лабораторные:", labs_ok)
print("Нет долга:", no_debt)
print("Допущен:", attendance_ok and labs_ok and no_debt)
