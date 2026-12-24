# ДЗ 5, задача 2 «Рост цены»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
result = 1

for i in range(n):
    result *= int(input())

print(f"Итого в {result} раз")
