# ДЗ 16, задача 4 «Форма регистрации»
# ИИ (Claude): спросил решение задачи, взял код

name = input()
email = input()

if not name:
    print("Не заполнено: имя")
if not email:
    print("Не заполнено: почта")
if name and email:
    print("Форма заполнена")
