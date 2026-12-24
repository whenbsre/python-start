# ДЗ 3, задача 13 «Факториал»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input("Число n: "))
result = 1

for i in range(1, n + 1):
    result *= i

print(f"{n}! = {result}")
