# ДЗ 16, задача 5 «Сколько строк заполнено»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
count = 0

for i in range(n):
    line = input()
    if line:
        count += 1

print("Заполнено:", count)
