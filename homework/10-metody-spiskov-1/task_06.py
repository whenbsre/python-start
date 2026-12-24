# ДЗ 10, задача 6 «Цены по возрастанию»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
prices = []

for i in range(n):
    prices.append(int(input()))

new_price = int(input())
position = 0

while position < len(prices) and prices[position] < new_price:
    position += 1

prices.insert(position, new_price)

print(prices)
