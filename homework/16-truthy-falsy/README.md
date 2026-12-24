# ДЗ 16. Глава 3.16: Truthy и Falsy

Семь задач из раздела [3.16 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html).

## Задание

1. [3.16.1 «Первым обслужат»](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p1) базовая
2. [3.16.2 «Остаток на складе»](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p2) базовая
3. [3.16.3 «Комментарий к заказу»](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p3) базовая
4. [3.16.4 «Форма регистрации»](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p4) базовая
5. [3.16.5 «Сколько строк заполнено»](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p5) базовая
6. [3.16.6 «Закончившиеся позиции»](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p6) базовая
7. [3.16.7 «Первый ответ в анкете»](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Первым обслужат | [3.16.1](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p1) |
| [`task_02.py`](task_02.py) | Остаток на складе | [3.16.2](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p2) |
| [`task_03.py`](task_03.py) | Комментарий к заказу | [3.16.3](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p3) |
| [`task_04.py`](task_04.py) | Форма регистрации | [3.16.4](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p4) |
| [`task_05.py`](task_05.py) | Сколько строк заполнено | [3.16.5](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p5) |
| [`task_06.py`](task_06.py) | Закончившиеся позиции | [3.16.6](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p6) |
| [`task_07.py`](task_07.py) | Первый ответ в анкете | [3.16.7](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `2`<br>`Ирина`<br>`Павел` | `Первым обслужат: Ирина` |
| `task_01.py` | `1`<br>`Сергей` | `Первым обслужат: Сергей` |
| `task_01.py` | `0` | `Очередь пуста` |
| `task_02.py` | `14` | `В наличии: 14` |
| `task_02.py` | `0` | `Товар закончился` |
| `task_02.py` | `1` | `В наличии: 1` |
| `task_03.py` | `позвонить за час` | `Комментарий: позвонить за час` |
| `task_03.py` | пустая строка | `Без комментария` |
| `task_03.py` | `0` | `Комментарий: 0` |
| `task_04.py` | `Анна`<br>`anna@mail.ru` | `Форма заполнена` |
| `task_04.py` | пустая строка<br>`anna@mail.ru` | `Не заполнено: имя` |
| `task_04.py` | пустая строка<br>пустая строка | `Не заполнено: имя`<br>`Не заполнено: почта` |
| `task_05.py` | `4`<br>`а`<br>пустая строка<br>`б`<br>пустая строка | `Заполнено: 2` |
| `task_05.py` | `2`<br>пустая строка<br>пустая строка | `Заполнено: 0` |
| `task_05.py` | `0` | `Заполнено: 0` |
| `task_06.py` | `5`<br>`12`<br>`0`<br>`7`<br>`0`<br>`0` | `Закончилось позиций: 3` |
| `task_06.py` | `2`<br>`3`<br>`4` | `Закончилось позиций: 0` |
| `task_06.py` | `0` | `Закончилось позиций: 0` |
| `task_07.py` | `3`<br>пустая строка<br>`чай`<br>`кофе` | `Первый ответ: №2, чай` |
| `task_07.py` | `2`<br>пустая строка<br>пустая строка | `Все ответы пустые` |
| `task_07.py` | `1`<br>`да` | `Первый ответ: №1, да` |
| `task_07.py` | `0` | `Все ответы пустые` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-16/index.html).
2. Сделайте коммит `homework 16: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
