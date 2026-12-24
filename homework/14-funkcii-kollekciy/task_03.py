# ДЗ 14, задача 3 «Оценки по фамилиям»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
names = []
grades = []

for i in range(n):
    names.append(input())

for i in range(n):
    grades.append(int(input()))

for name, grade in zip(names, grades):
    print(f"{name}: {grade}")
