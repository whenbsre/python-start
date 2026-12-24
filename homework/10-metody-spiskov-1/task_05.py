# ДЗ 10, задача 5 «Черновик расписания»
# ИИ (Claude): спросил решение задачи, взял код

lessons = ["Математика", "Физика", "История"]
new_lesson = input()

draft = lessons.copy()
draft.append(new_lesson)

print("Основное:", lessons)
print("Черновик:", draft)
