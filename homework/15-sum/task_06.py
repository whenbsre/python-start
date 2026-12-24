# ДЗ 15, задача 6 «Доля просроченных доставок»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
late = []

for i in range(n):
    late.append(int(input()) > 0)

if n == 0:
    print("Доставок нет")
else:
    print(f"Просрочено: {sum(late) / n * 100:.2f}%")
