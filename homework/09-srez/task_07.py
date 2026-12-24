# ДЗ 9, задача 7 «Расписание из строк»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())

start = slice(0, 5)
end = slice(6, 11)
room = slice(12, None)

for i in range(n):
    line = input()
    print(f"{line[room]}: начало {line[start]}, конец {line[end]}")
