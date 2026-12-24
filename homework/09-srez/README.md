# ДЗ 9. Глава 3.9: Объект slice

Семь задач из раздела [3.9 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html).

## Задание

1. [3.9.1 «Дата без разделителей»](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p1) базовая
2. [3.9.2 «Артикул товара»](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p2) базовая
3. [3.9.3 «Параметры среза»](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p3) базовая
4. [3.9.4 «Первые три результата»](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p4) базовая
5. [3.9.5 «Номер поезда и вагона»](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p5) базовая
6. [3.9.6 «Каждый второй день»](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p6) средняя
7. [3.9.7 «Расписание из строк»](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Дата без разделителей | [3.9.1](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p1) |
| [`task_02.py`](task_02.py) | Артикул товара | [3.9.2](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p2) |
| [`task_03.py`](task_03.py) | Параметры среза | [3.9.3](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p3) |
| [`task_04.py`](task_04.py) | Первые три результата | [3.9.4](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p4) |
| [`task_05.py`](task_05.py) | Номер поезда и вагона | [3.9.5](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p5) |
| [`task_06.py`](task_06.py) | Каждый второй день | [3.9.6](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p6) |
| [`task_07.py`](task_07.py) | Расписание из строк | [3.9.7](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `20251109` | `09.11.2025` |
| `task_01.py` | `19990101` | `01.01.1999` |
| `task_01.py` | `20240229` | `29.02.2024` |
| `task_02.py` | `KB-0450-BLK` | `Вид: KB`<br>`Номер: 0450`<br>`Цвет: BLK` |
| `task_02.py` | `MS-1200-WHT` | `Вид: MS`<br>`Номер: 1200`<br>`Цвет: WHT` |
| `task_03.py` | `2`<br>`8`<br>`2` | `start: 2`<br>`stop: 8`<br>`step: 2`<br>`[2, 4, 6]` |
| `task_03.py` | `0`<br>`10`<br>`3` | `start: 0`<br>`stop: 10`<br>`step: 3`<br>`[0, 3, 6, 9]` |
| `task_03.py` | `8`<br>`2`<br>`-2` | `start: 8`<br>`stop: 2`<br>`step: -2`<br>`[8, 6, 4]` |
| `task_04.py` | `KMRTA` | `Призёры: KMR` |
| `task_04.py` | `BC` | `Призёры: BC` |
| `task_04.py` | `XYZ` | `Призёры: XYZ` |
| `task_05.py` | `0123A07B` | `Поезд 0123, вагон 07, класс A, место B` |
| `task_05.py` | `0750K12C` | `Поезд 0750, вагон 12, класс K, место C` |
| `task_06.py` | `5072913` | `Через день: 5793`<br>`С конца: 3192705` |
| `task_06.py` | `4` | `Через день: 4`<br>`С конца: 4` |
| `task_06.py` | пустая строка | `Через день:`<br>`С конца:` |
| `task_07.py` | `2`<br>`09:30-11:05 ауд.214`<br>`11:15-12:50 ауд.108` | `ауд.214: начало 09:30, конец 11:05`<br>`ауд.108: начало 11:15, конец 12:50` |
| `task_07.py` | `1`<br>`14:00-15:35 ауд.2` | `ауд.2: начало 14:00, конец 15:35` |
| `task_07.py` | `0` | пустая строка |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-9/index.html).
2. Сделайте коммит `homework 09: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
