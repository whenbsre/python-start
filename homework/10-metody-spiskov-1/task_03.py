# ДЗ 10, задача 3 «Поставка на склад»
# ИИ (Claude): спросил решение задачи, взял код

boxes = [101, 102, 103]
n = int(input())
new_boxes = []

for i in range(n):
    new_boxes.append(int(input()))

boxes.extend(new_boxes)

print(boxes)
