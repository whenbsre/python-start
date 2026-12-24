# ДЗ 2, задача 7 «Давление в шинах»
# ИИ (Claude): спросил решение задачи, взял код

pressure = float(input("Давление, бар: "))

if pressure < 2.2:
    print("Подкачайте шины")
elif pressure <= 2.5:
    print("Давление в норме")
else:
    print("Снизьте давление")
