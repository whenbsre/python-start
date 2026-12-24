# ДЗ 9, задача 3 «Параметры среза»
# ИИ (Claude): спросил решение задачи, взял код

start = int(input())
stop = int(input())
step = int(input())

part = slice(start, stop, step)
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print("start:", part.start)
print("stop:", part.stop)
print("step:", part.step)
print(numbers[part])
