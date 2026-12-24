# ДЗ 12, задача 2 «Доступ по списку»
# ИИ (Claude): спросил решение задачи, взял код

users = ["admin", "olga", "ivan"]
name = input()

if name not in users:
    print("Доступ закрыт")
else:
    print("Добро пожаловать")
