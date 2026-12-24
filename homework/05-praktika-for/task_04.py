# ДЗ 5, задача 4 «Удвоенные буквы»
# ИИ (Claude): спросил решение задачи, взял код

word = input()
result = ""

for letter in word:
    result += letter * 2

print(result)
