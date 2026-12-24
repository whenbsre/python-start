# ДЗ 17, задача 4 «Телефон для связи»
# ИИ (Claude): спросил решение задачи, взял код

mobile = input()
home = input()
work = input()

print("Телефон для связи:", mobile or home or work or "не указан")
