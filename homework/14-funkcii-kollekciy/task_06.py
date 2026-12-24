# ДЗ 14, задача 6 «Маршрут туда и обратно»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
stops = []

for i in range(n):
    stops.append(input())

print(*stops, sep=" - ")
print(*reversed(stops), sep=" - ")
