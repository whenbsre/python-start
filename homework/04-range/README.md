# ДЗ 4. Глава 3.4: Функция range()

Семь задач из раздела [3.4 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html).

## Задание

1. [3.4.1 «Чётные до n»](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p1) базовая
2. [3.4.2 «Отсчёт через три»](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p2) базовая
3. [3.4.3 «Метки на шкале»](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p3) базовая
4. [3.4.4 «Каждый второй товар»](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p4) базовая
5. [3.4.5 «Кратные трём»](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p5) базовая
6. [3.4.6 «Отметки на дистанции»](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p6) средняя
7. [3.4.7 «Прирост по дням»](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Чётные до n | [3.4.1](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p1) |
| [`task_02.py`](task_02.py) | Отсчёт через три | [3.4.2](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p2) |
| [`task_03.py`](task_03.py) | Метки на шкале | [3.4.3](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p3) |
| [`task_04.py`](task_04.py) | Каждый второй товар | [3.4.4](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p4) |
| [`task_05.py`](task_05.py) | Кратные трём | [3.4.5](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p5) |
| [`task_06.py`](task_06.py) | Отметки на дистанции | [3.4.6](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p6) |
| [`task_07.py`](task_07.py) | Прирост по дням | [3.4.7](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `9` | `2 4 6 8` |
| `task_01.py` | `10` | `2 4 6 8 10` |
| `task_01.py` | `1` | пустая строка |
| `task_02.py` | `7` | `7`<br>`4`<br>`1` |
| `task_02.py` | `9` | `9`<br>`6`<br>`3`<br>`0` |
| `task_02.py` | `0` | `0` |
| `task_03.py` | `0`<br>`100`<br>`25` | `[0, 25, 50, 75]` |
| `task_03.py` | `5`<br>`6`<br>`10` | `[5]` |
| `task_03.py` | `10`<br>`40`<br>`10` | `[10, 20, 30]` |
| `task_04.py` | `prices = [120, 80, 450, 45, 990, 300, 75]` | `120`<br>`450`<br>`990`<br>`75`<br>`Сумма: 1635` |
| `task_04.py` | `prices = [60, 40, 25, 10]` | `60`<br>`25`<br>`Сумма: 85` |
| `task_04.py` | `prices = [500]` | `500`<br>`Сумма: 500` |
| `task_05.py` | `10` | `Сумма: 18` |
| `task_05.py` | `2` | `Сумма: 0` |
| `task_05.py` | `30` | `Сумма: 165` |
| `task_06.py` | `2000` | `[500, 1000, 1500, 2000]`<br>`Отметок: 4` |
| `task_06.py` | `1800` | `[500, 1000, 1500]`<br>`Отметок: 3` |
| `task_06.py` | `300` | `[]`<br>`Отметок: 0` |
| `task_07.py` | `5`<br>`2`<br>`4` | `Всего: 32 км` |
| `task_07.py` | `20`<br>`-3`<br>`5` | `Всего: 70 км` |
| `task_07.py` | `8`<br>`4`<br>`1` | `Всего: 8 км` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-4/index.html).
2. Сделайте коммит `homework 04: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
