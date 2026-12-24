# ДЗ 17, задача 6 «Первое отрицательное»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
result = None

for i in range(n):
    number = int(input())
    if number < 0 and result is None:
        result = number

if result is None:
    print("Отрицательных нет")
else:
    print("Первое отрицательное:", result)
