# ДЗ 5. Глава 3.5: Практика for in

Семь задач из раздела [3.5 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html).

## Задание

1. [3.5.1 «Шаги за неделю»](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p1) базовая
2. [3.5.2 «Рост цены»](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p2) базовая
3. [3.5.3 «Отличные оценки»](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p3) базовая
4. [3.5.4 «Удвоенные буквы»](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p4) базовая
5. [3.5.5 «Чётные заказы»](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p5) базовая
6. [3.5.6 «Крупные цифры кода»](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p6) средняя
7. [3.5.7 «Самый холодный день»](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Шаги за неделю | [3.5.1](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p1) |
| [`task_02.py`](task_02.py) | Рост цены | [3.5.2](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p2) |
| [`task_03.py`](task_03.py) | Отличные оценки | [3.5.3](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p3) |
| [`task_04.py`](task_04.py) | Удвоенные буквы | [3.5.4](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p4) |
| [`task_05.py`](task_05.py) | Чётные заказы | [3.5.5](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p5) |
| [`task_06.py`](task_06.py) | Крупные цифры кода | [3.5.6](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p6) |
| [`task_07.py`](task_07.py) | Самый холодный день | [3.5.7](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `8000`<br>`7500`<br>`9000`<br>`6000`<br>`10000`<br>`12000`<br>`4500` | `Всего шагов: 57000` |
| `task_01.py` | `0`<br>`0`<br>`0`<br>`0`<br>`0`<br>`0`<br>`0` | `Всего шагов: 0` |
| `task_02.py` | `3`<br>`2`<br>`3`<br>`2` | `Итого в 12 раз` |
| `task_02.py` | `1`<br>`5` | `Итого в 5 раз` |
| `task_02.py` | `0` | `Итого в 1 раз` |
| `task_03.py` | `5`<br>`5`<br>`4`<br>`5`<br>`3`<br>`5` | `Пятёрок: 3` |
| `task_03.py` | `3`<br>`4`<br>`4`<br>`3` | `Пятёрок: 0` |
| `task_03.py` | `0` | `Пятёрок: 0` |
| `task_04.py` | `кот` | `ккоотт` |
| `task_04.py` | `Я` | `ЯЯ` |
| `task_04.py` | пустая строка | пустая строка |
| `task_05.py` | `5`<br>`120`<br>`75`<br>`200`<br>`33`<br>`20` | `Сумма чётных: 340` |
| `task_05.py` | `2`<br>`7`<br>`9` | `Сумма чётных: 0` |
| `task_05.py` | `0` | `Сумма чётных: 0` |
| `task_06.py` | `4073915` | `Цифр больше 6: 2` |
| `task_06.py` | `123456` | `Цифр больше 6: 0` |
| `task_06.py` | `98797` | `Цифр больше 6: 5` |
| `task_07.py` | `5`<br>`-2`<br>`1`<br>`-7`<br>`0`<br>`-7` | `Холоднее всего: -7 (день 3)` |
| `task_07.py` | `1`<br>`4` | `Холоднее всего: 4 (день 1)` |
| `task_07.py` | `3`<br>`-1`<br>`-3`<br>`-10` | `Холоднее всего: -10 (день 3)` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-5/index.html).
2. Сделайте коммит `homework 05: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
