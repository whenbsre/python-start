# ДЗ 14, задача 4 «Была ли жара»
# ИИ (Claude): спросил решение задачи, взял код

n = int(input())
checks = []

for i in range(n):
    checks.append(int(input()) > 30)

if any(checks):
    print("Жара была")
else:
    print("Жары не было")
