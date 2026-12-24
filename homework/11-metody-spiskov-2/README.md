# ДЗ 11. Глава 3.11: Методы списков: часть 2

Семь задач из раздела [3.11 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html).

## Задание

1. [3.11.1 «Последний ответ»](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p1) базовая
2. [3.11.2 «Вызов следующего клиента»](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p2) базовая
3. [3.11.3 «Сколько троек»](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p3) базовая
4. [3.11.4 «Показания по возрастанию»](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p4) базовая
5. [3.11.5 «Очистка корзины»](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p5) базовая
6. [3.11.6 «Позиция товара»](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p6) средняя
7. [3.11.7 «Три лучших результата»](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Последний ответ | [3.11.1](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p1) |
| [`task_02.py`](task_02.py) | Вызов следующего клиента | [3.11.2](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p2) |
| [`task_03.py`](task_03.py) | Сколько троек | [3.11.3](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p3) |
| [`task_04.py`](task_04.py) | Показания по возрастанию | [3.11.4](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p4) |
| [`task_05.py`](task_05.py) | Очистка корзины | [3.11.5](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p5) |
| [`task_06.py`](task_06.py) | Позиция товара | [3.11.6](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p6) |
| [`task_07.py`](task_07.py) | Три лучших результата | [3.11.7](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `3`<br>`да`<br>`нет`<br>`может быть` | `Убран: может быть`<br>`['да', 'нет']` |
| `task_01.py` | `1`<br>`да` | `Убран: да`<br>`[]` |
| `task_02.py` | `3`<br>`А-17`<br>`А-18`<br>`Б-04` | `Вызван: А-17`<br>`['А-18', 'Б-04']` |
| `task_02.py` | `1`<br>`А-01` | `Вызван: А-01`<br>`[]` |
| `task_03.py` | `5`<br>`3`<br>`4`<br>`3`<br>`5`<br>`2` | `Троек: 2` |
| `task_03.py` | `2`<br>`5`<br>`4` | `Троек: 0` |
| `task_03.py` | `0` | `Троек: 0` |
| `task_04.py` | `5`<br>`120`<br>`80`<br>`95`<br>`200`<br>`80` | `[80, 80, 95, 120, 200]` |
| `task_04.py` | `1`<br>`50` | `[50]` |
| `task_04.py` | `0` | `[]` |
| `task_05.py` | `чай`<br>`сахар`<br>`конец` | `['чай', 'сахар']`<br>`[]` |
| `task_05.py` | `конец` | `[]`<br>`[]` |
| `task_06.py` | `4`<br>`чай`<br>`кофе`<br>`какао`<br>`молоко`<br>`какао` | `Позиция: 3` |
| `task_06.py` | `2`<br>`чай`<br>`кофе`<br>`чай` | `Позиция: 1` |
| `task_07.py` | `5`<br>`70`<br>`95`<br>`82`<br>`95`<br>`60` | `Лучшие: [95, 95, 82]`<br>`Исходный: [70, 95, 82, 95, 60]` |
| `task_07.py` | `3`<br>`10`<br>`30`<br>`20` | `Лучшие: [30, 20, 10]`<br>`Исходный: [10, 30, 20]` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-11/index.html).
2. Сделайте коммит `homework 11: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
