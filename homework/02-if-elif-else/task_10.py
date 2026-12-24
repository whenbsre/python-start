# ДЗ 2, задача 10 «Исправьте программу: надёжность пароля»
# ИИ (Claude): спросил решение задачи, взял код

password = input("Пароль: ")
length = len(password)
if length >= 12:
    print("Надёжный пароль")
elif length >= 8:
    print("Средний пароль")
else:
    print("Слабый пароль")
