"""
ДЗ 9, задача 3 «Параметры среза»

Вводятся три целых числа: начало, конец и шаг (шаг не равен нулю). Создайте срез из этих чисел,
выведите три его параметра по одному в строке в форме start: …, stop: …, step: …, а четвёртой
строкой — срез списка [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], заданный этим объектом.

Пример 1
Ввод:
  2
  8
  2
Вывод:
  start: 2
  stop: 8
  step: 2
  [2, 4, 6]

Пример 2
Ввод:
  0
  10
  3
Вывод:
  start: 0
  stop: 10
  step: 3
  [0, 3, 6, 9]

Пример 3
Ввод:
  8
  2
  -2
Вывод:
  start: 8
  stop: 2
  step: -2
  [8, 6, 4]

ИИ (Claude): спросил решение задачи, взял код
"""

start = int(input())
stop = int(input())
step = int(input())

part = slice(start, stop, step)
numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print("start:", part.start)
print("stop:", part.stop)
print("step:", part.step)
print(numbers[part])
