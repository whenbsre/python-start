# ДЗ 17, задача 5 «Профиль пользователя»
# ИИ (Claude): спросил решение задачи, взял код

nick = input()
city = input()
phone = input()
email = input()

print("Ник:", nick or "аноним")
print("Город:", city or "не указан")
print("Контакт:", phone or email or "нет контактов")
