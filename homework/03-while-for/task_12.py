# ДЗ 3, задача 12 «Слов в строке»
# ИИ (Claude): спросил решение задачи, взял код

phrase = input("Фраза: ")
count = 0

for symbol in phrase:
    if symbol == " ":
        count += 1

if phrase != "":
    count += 1

print("Слов:", count)
