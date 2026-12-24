# ДЗ 17. Глава 3.17: and, or и None

Семь задач из раздела [3.17 задачника](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html).

## Задание

1. [3.17.1 «Гость без имени»](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p1) базовая
2. [3.17.2 «Город доставки по умолчанию»](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p2) базовая
3. [3.17.3 «Что вернут and и or»](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p3) базовая
4. [3.17.4 «Телефон для связи»](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p4) базовая
5. [3.17.5 «Профиль пользователя»](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p5) базовая
6. [3.17.6 «Первое отрицательное»](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p6) базовая
7. [3.17.7 «Срочный заказ в начале»](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p7) средняя

## Файлы

В каждом файле есть условие задачи и место для решения. Пишите программу после строки `# Решение`.

| Файл | Задача | Номер в задачнике |
|---|---|---|
| [`task_01.py`](task_01.py) | Гость без имени | [3.17.1](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p1) |
| [`task_02.py`](task_02.py) | Город доставки по умолчанию | [3.17.2](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p2) |
| [`task_03.py`](task_03.py) | Что вернут and и or | [3.17.3](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p3) |
| [`task_04.py`](task_04.py) | Телефон для связи | [3.17.4](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p4) |
| [`task_05.py`](task_05.py) | Профиль пользователя | [3.17.5](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p5) |
| [`task_06.py`](task_06.py) | Первое отрицательное | [3.17.6](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p6) |
| [`task_07.py`](task_07.py) | Срочный заказ в начале | [3.17.7](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html#p7) |

## Проверка

Каждая программа запущена на всех примерах, вывод совпал.

| Файл | Ввод | Вывод |
|---|---|---|
| `task_01.py` | `Мария` | `Здравствуйте, Мария` |
| `task_01.py` | пустая строка | `Здравствуйте, Гость` |
| `task_02.py` | `Казань` | `Доставка в город: Казань` |
| `task_02.py` | пустая строка | `Доставка в город: Москва` |
| `task_03.py` | `0`<br>`5` | `0`<br>`5` |
| `task_03.py` | `3`<br>`7` | `7`<br>`3` |
| `task_03.py` | `0`<br>`0` | `0`<br>`0` |
| `task_04.py` | пустая строка<br>пустая строка<br>`333` | `Телефон для связи: 333` |
| `task_04.py` | `111`<br>`222`<br>`333` | `Телефон для связи: 111` |
| `task_04.py` | пустая строка<br>пустая строка<br>пустая строка | `Телефон для связи: не указан` |
| `task_05.py` | `fox`<br>`Казань`<br>`+7900`<br>`fox@mail.ru` | `Ник: fox`<br>`Город: Казань`<br>`Контакт: +7900` |
| `task_05.py` | пустая строка<br>пустая строка<br>пустая строка<br>`fox@mail.ru` | `Ник: аноним`<br>`Город: не указан`<br>`Контакт: fox@mail.ru` |
| `task_05.py` | пустая строка<br>пустая строка<br>пустая строка<br>пустая строка | `Ник: аноним`<br>`Город: не указан`<br>`Контакт: нет контактов` |
| `task_06.py` | `4`<br>`5`<br>`-3`<br>`8`<br>`-1` | `Первое отрицательное: -3` |
| `task_06.py` | `3`<br>`1`<br>`2`<br>`3` | `Отрицательных нет` |
| `task_06.py` | `0` | `Отрицательных нет` |
| `task_07.py` | `2`<br>`срочно`<br>`обычный` | `Начать со срочного` |
| `task_07.py` | `2`<br>`обычный`<br>`срочно` | `Обычная очередь` |
| `task_07.py` | `0` | `Обычная очередь` |

## Как сдать

1. Решите задачи в файлах `task_01.py` … `task_07.py` и проверьте каждую по примерам в [задачнике](https://python-theory-makarov.vercel.app/zadachnik/3-17/index.html).
2. Сделайте коммит `homework 17: задачи 1–7` и отправьте его на GitHub. Порядок сдачи — в [`docs/SUBMIT.md`](../../docs/SUBMIT.md).
