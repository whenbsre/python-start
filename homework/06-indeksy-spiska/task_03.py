# ДЗ 6, задача 3 «С последнего к первому»
# ИИ (Claude): спросил решение задачи, взял код

prices = [int(input()), int(input()), int(input()), int(input()), int(input())]

for i in range(len(prices) - 1, -1, -1):
    print(prices[i])
