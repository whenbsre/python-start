# ДЗ 15. Глава 3.15: Функция sum()

Семь задач из раздела [3.15 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html).

## Задание

1. [3.15.1 «Сумма покупок»](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p1) базовая
2. [3.15.2 «Средний чек»](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p2) базовая
3. [3.15.3 «Баланс карты»](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p3) базовая
4. [3.15.4 «Отличные оценки»](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p4) базовая
5. [3.15.5 «Вес багажа»](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p5) базовая
6. [3.15.6 «Доля просроченных доставок»](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p6) средняя
7. [3.15.7 «Дни теплее среднего»](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Сумма покупок | [3.15.1](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p1) |
| [`task_02.py`](task_02.py) | Средний чек | [3.15.2](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p2) |
| [`task_03.py`](task_03.py) | Баланс карты | [3.15.3](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p3) |
| [`task_04.py`](task_04.py) | Отличные оценки | [3.15.4](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p4) |
| [`task_05.py`](task_05.py) | Вес багажа | [3.15.5](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p5) |
| [`task_06.py`](task_06.py) | Доля просроченных доставок | [3.15.6](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p6) |
| [`task_07.py`](task_07.py) | Дни теплее среднего | [3.15.7](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `3`<br>`120`<br>`80`<br>`450` | `Итого: 650` |
| `task_01.py` | `1`<br>`999` | `Итого: 999` |
| `task_01.py` | `0` | `Итого: 0` |
| `task_02.py` | `3`<br>`120`<br>`250`<br>`310` | `Средний чек: 226.67` |
| `task_02.py` | `2`<br>`100`<br>`300` | `Средний чек: 200.00` |
| `task_02.py` | `0` | `Чеков нет` |
| `task_03.py` | `1000`<br>`3`<br>`500`<br>`-200`<br>`-150` | `Баланс: 1150` |
| `task_03.py` | `300`<br>`1`<br>`-400` | `Баланс: -100` |
| `task_03.py` | `250`<br>`0` | `Баланс: 250` |
| `task_04.py` | `5`<br>`5`<br>`4`<br>`5`<br>`3`<br>`5` | `Пятёрок: 3` |
| `task_04.py` | `3`<br>`4`<br>`4`<br>`3` | `Пятёрок: 0` |
| `task_04.py` | `0` | `Пятёрок: 0` |
| `task_05.py` | `3`<br>`12.5`<br>`7.3`<br>`9.2` | `Общий вес: 29.00 кг` |
| `task_05.py` | `1`<br>`23.4` | `Общий вес: 23.40 кг` |
| `task_05.py` | `0` | `Общий вес: 0.00 кг` |
| `task_06.py` | `8`<br>`0`<br>`0`<br>`2`<br>`0`<br>`0`<br>`0`<br>`0`<br>`0` | `Просрочено: 12.50%` |
| `task_06.py` | `3`<br>`1`<br>`0`<br>`0` | `Просрочено: 33.33%` |
| `task_06.py` | `4`<br>`0`<br>`0`<br>`0`<br>`0` | `Просрочено: 0.00%` |
| `task_06.py` | `0` | `Доставок нет` |
| `task_07.py` | `5`<br>`18`<br>`20`<br>`22`<br>`24`<br>`26` | `Дней теплее среднего: 2` |
| `task_07.py` | `3`<br>`10`<br>`10`<br>`10` | `Дней теплее среднего: 0` |
| `task_07.py` | `1`<br>`15` | `Дней теплее среднего: 0` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-15/index.html).
2. Сделайте коммит `homework 15: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
