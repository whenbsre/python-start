# ДЗ 10. Глава 3.10: Методы списков: часть 1

Семь задач из раздела [3.10 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html).

## Задание

1. [3.10.1 «Список покупок»](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p1) базовая
2. [3.10.2 «Срочный заказ»](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p2) базовая
3. [3.10.3 «Поставка на склад»](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p3) базовая
4. [3.10.4 «Отмена записи»](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p4) базовая
5. [3.10.5 «Черновик расписания»](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p5) базовая
6. [3.10.6 «Цены по возрастанию»](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p6) средняя
7. [3.10.7 «Два филиала»](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Список покупок | [3.10.1](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p1) |
| [`task_02.py`](task_02.py) | Срочный заказ | [3.10.2](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p2) |
| [`task_03.py`](task_03.py) | Поставка на склад | [3.10.3](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p3) |
| [`task_04.py`](task_04.py) | Отмена записи | [3.10.4](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p4) |
| [`task_05.py`](task_05.py) | Черновик расписания | [3.10.5](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p5) |
| [`task_06.py`](task_06.py) | Цены по возрастанию | [3.10.6](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p6) |
| [`task_07.py`](task_07.py) | Два филиала | [3.10.7](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `хлеб`<br>`молоко`<br>`хватит` | `['хлеб', 'молоко']`<br>`Товаров: 2` |
| `task_01.py` | `хватит` | `[]`<br>`Товаров: 0` |
| `task_01.py` | `сыр`<br>`хватит` | `['сыр']`<br>`Товаров: 1` |
| `task_02.py` | `1050` | `[1050, 1041, 1042, 1043]` |
| `task_02.py` | `1` | `[1, 1041, 1042, 1043]` |
| `task_03.py` | `2`<br>`201`<br>`202` | `[101, 102, 103, 201, 202]` |
| `task_03.py` | `0` | `[101, 102, 103]` |
| `task_03.py` | `1`<br>`999` | `[101, 102, 103, 999]` |
| `task_04.py` | `Ким` | `['Орлов', 'Серова', 'Попов']` |
| `task_04.py` | `Орлов` | `['Серова', 'Ким', 'Попов']` |
| `task_04.py` | `Попов` | `['Орлов', 'Серова', 'Ким']` |
| `task_05.py` | `Информатика` | `Основное: ['Математика', 'Физика', 'История']`<br>`Черновик: ['Математика', 'Физика', 'История', 'Информатика']` |
| `task_05.py` | `Химия` | `Основное: ['Математика', 'Физика', 'История']`<br>`Черновик: ['Математика', 'Физика', 'История', 'Химия']` |
| `task_06.py` | `4`<br>`100`<br>`250`<br>`400`<br>`900`<br>`300` | `[100, 250, 300, 400, 900]` |
| `task_06.py` | `3`<br>`100`<br>`200`<br>`300`<br>`50` | `[50, 100, 200, 300]` |
| `task_06.py` | `3`<br>`100`<br>`200`<br>`300`<br>`500` | `[100, 200, 300, 500]` |
| `task_06.py` | `0`<br>`70` | `[70]` |
| `task_07.py` | `2`<br>`11`<br>`12`<br>`3`<br>`21`<br>`22`<br>`23` | `[11, 12, 21, 22, 23]`<br>`Всего: 5` |
| `task_07.py` | `0`<br>`1`<br>`5` | `[5]`<br>`Всего: 1` |
| `task_07.py` | `1`<br>`7`<br>`0` | `[7]`<br>`Всего: 1` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-10/index.html).
2. Сделайте коммит `homework 10: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
