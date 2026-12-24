# ДЗ 12. Глава 3.12: Методы списков: часть 3

Семь задач из раздела [3.12 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html).

## Задание

1. [3.12.1 «Праздничный день»](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p1) базовая
2. [3.12.2 «Доступ по списку»](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p2) базовая
3. [3.12.3 «Время в обратном порядке»](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p3) базовая
4. [3.12.4 «Убрать последнюю покупку»](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p4) базовая
5. [3.12.5 «Совпали ли заказы»](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p5) базовая
6. [3.12.6 «Вырезать диапазон»](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p6) средняя
7. [3.12.7 «Равны и одинаковы»](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Праздничный день | [3.12.1](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p1) |
| [`task_02.py`](task_02.py) | Доступ по списку | [3.12.2](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p2) |
| [`task_03.py`](task_03.py) | Время в обратном порядке | [3.12.3](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p3) |
| [`task_04.py`](task_04.py) | Убрать последнюю покупку | [3.12.4](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p4) |
| [`task_05.py`](task_05.py) | Совпали ли заказы | [3.12.5](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p5) |
| [`task_06.py`](task_06.py) | Вырезать диапазон | [3.12.6](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p6) |
| [`task_07.py`](task_07.py) | Равны и одинаковы | [3.12.7](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `7` | `Праздник` |
| `task_01.py` | `15` | `Рабочий день` |
| `task_01.py` | `8` | `Праздник` |
| `task_01.py` | `9` | `Рабочий день` |
| `task_02.py` | `olga` | `Добро пожаловать` |
| `task_02.py` | `guest` | `Доступ закрыт` |
| `task_03.py` | `4`<br>`62`<br>`60`<br>`61`<br>`65` | `[65, 61, 60, 62]` |
| `task_03.py` | `1`<br>`70` | `[70]` |
| `task_04.py` | `3`<br>`хлеб`<br>`сыр`<br>`чай` | `['хлеб', 'сыр']` |
| `task_04.py` | `1`<br>`молоко` | `[]` |
| `task_05.py` | `2`<br>`чай`<br>`сахар`<br>`чай`<br>`сахар` | `Заказы совпадают` |
| `task_05.py` | `2`<br>`чай`<br>`сахар`<br>`сахар`<br>`чай` | `Заказы разные` |
| `task_05.py` | `0` | `Заказы совпадают` |
| `task_06.py` | `5`<br>`а`<br>`б`<br>`в`<br>`г`<br>`д`<br>`2`<br>`3` | `['а', 'г', 'д']` |
| `task_06.py` | `3`<br>`а`<br>`б`<br>`в`<br>`1`<br>`3` | `[]` |
| `task_06.py` | `3`<br>`а`<br>`б`<br>`в`<br>`2`<br>`2` | `['а', 'в']` |
| `task_07.py` | `3`<br>`1`<br>`2`<br>`3`<br>`4` | `a == b: True`<br>`a is b: False`<br>`a is c: True`<br>`a: [1, 2, 3, 4]`<br>`b: [1, 2, 3]`<br>`a == b: False` |
| `task_07.py` | `0`<br>`7` | `a == b: True`<br>`a is b: False`<br>`a is c: True`<br>`a: [7]`<br>`b: []`<br>`a == b: False` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-12/index.html).
2. Сделайте коммит `homework 12: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
