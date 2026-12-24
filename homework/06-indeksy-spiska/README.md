# ДЗ 6. Глава 3.6: Перебор списка по индексам

Семь задач из раздела [3.6 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html).

## Задание

1. [3.6.1 «Бонус к баллам»](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p1) базовая
2. [3.6.2 «Позиции и значения»](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p2) базовая
3. [3.6.3 «С последнего к первому»](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p3) базовая
4. [3.6.4 «Нумерованный список покупок»](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p4) базовая
5. [3.6.5 «Сумма на чётных позициях»](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p5) базовая
6. [3.6.6 «Дни роста продаж»](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p6) средняя
7. [3.6.7 «Повторные запросы»](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Бонус к баллам | [3.6.1](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p1) |
| [`task_02.py`](task_02.py) | Позиции и значения | [3.6.2](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p2) |
| [`task_03.py`](task_03.py) | С последнего к первому | [3.6.3](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p3) |
| [`task_04.py`](task_04.py) | Нумерованный список покупок | [3.6.4](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p4) |
| [`task_05.py`](task_05.py) | Сумма на чётных позициях | [3.6.5](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p5) |
| [`task_06.py`](task_06.py) | Дни роста продаж | [3.6.6](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p6) |
| [`task_07.py`](task_07.py) | Повторные запросы | [3.6.7](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `60`<br>`75`<br>`82`<br>`90` | `[65, 80, 87, 95]` |
| `task_01.py` | `0`<br>`0`<br>`0`<br>`0` | `[5, 5, 5, 5]` |
| `task_02.py` | `120`<br>`135`<br>`150`<br>`171` | `0: 120`<br>`1: 135`<br>`2: 150`<br>`3: 171` |
| `task_02.py` | `5`<br>`5`<br>`5`<br>`5` | `0: 5`<br>`1: 5`<br>`2: 5`<br>`3: 5` |
| `task_03.py` | `100`<br>`250`<br>`80`<br>`300`<br>`45` | `45`<br>`300`<br>`80`<br>`250`<br>`100` |
| `task_03.py` | `7`<br>`7`<br>`7`<br>`7`<br>`7` | `7`<br>`7`<br>`7`<br>`7`<br>`7` |
| `task_04.py` | `молоко`<br>`хлеб`<br>`сыр`<br>`яйца` | `1) молоко`<br>`2) хлеб`<br>`3) сыр`<br>`4) яйца` |
| `task_04.py` | `a`<br>`b`<br>`c`<br>`d` | `1) a`<br>`2) b`<br>`3) c`<br>`4) d` |
| `task_05.py` | `100`<br>`50`<br>`120`<br>`40`<br>`140`<br>`30` | `Сумма: 360` |
| `task_05.py` | `1`<br>`1`<br>`1`<br>`1`<br>`1`<br>`1` | `Сумма: 3` |
| `task_06.py` | `10`<br>`12`<br>`11`<br>`15`<br>`15`<br>`20` | `Дней роста: 3` |
| `task_06.py` | `9`<br>`8`<br>`7`<br>`6`<br>`5`<br>`4` | `Дней роста: 0` |
| `task_06.py` | `5`<br>`5`<br>`5`<br>`5`<br>`5`<br>`5` | `Дней роста: 0` |
| `task_07.py` | `4`<br>`4`<br>`7`<br>`7`<br>`7`<br>`2` | `Повторов подряд: 3` |
| `task_07.py` | `1`<br>`2`<br>`3`<br>`4`<br>`5`<br>`6` | `Повторов подряд: 0` |
| `task_07.py` | `9`<br>`9`<br>`9`<br>`9`<br>`9`<br>`9` | `Повторов подряд: 5` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-6/index.html).
2. Сделайте коммит `homework 06: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
