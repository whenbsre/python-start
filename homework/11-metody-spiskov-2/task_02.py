# ДЗ 11, задача 2 «Вызов следующего клиента»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
queue = []

for i in range(n):
    queue.append(input())

client = queue.pop(0)

print("Вызван:", client)
print(queue)
