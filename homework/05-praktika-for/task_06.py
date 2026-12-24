# ДЗ 5, задача 6 «Крупные цифры кода»
# ИИ (Claude): спросил решение задачи, взял код

code = input()
count = 0

for digit in code:
    if int(digit) > 6:
        count += 1

print("Цифр больше 6:", count)
