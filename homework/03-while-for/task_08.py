# ДЗ 3, задача 8 «Угадай число»
# ИИ (Claude): спросил решение задачи, взял код

secret = 37
attempt = 1

while attempt <= 5:
    guess = int(input("Ваша догадка: "))
    if guess == secret:
        print("Угадано с попытки", attempt)
        break
    elif guess < secret:
        print("Больше")
    else:
        print("Меньше")
    attempt += 1
else:
    print("Попытки закончились")
