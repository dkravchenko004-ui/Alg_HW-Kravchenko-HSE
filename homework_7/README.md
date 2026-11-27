# Homework 7

Три задачи на кучи: два способа собрать min-heap, k-й максимум,
heapsort на месте.

Сдача в репозитории:

- `/homework_7/makeheap/`
- `/homework_7/kth/`
- `/homework_7/heapsort/`

В каждой задаче есть:

- `solution.py` — код решения
- `test_*.py` — тесты (`unittest`)
- `README.md` — идея, сложность `O(...)`, пошаговая визуализация

В `makeheap/` дополнительно [сложность.md](makeheap/сложность.md) —
сумма для `O(N)`. Сравнение времени — таблица в README и функция
`compare_times`.

## Структура

```text
homework_7/
├── README.md
├── makeheap/
├── kth/
└── heapsort/
```

## Требования

- Python 3.8+
- Стандартная библиотека (`unittest`, `heapq` только во второй
  реализации k-th)
- В makeheap и heapsort `heapq` не используем
- Heapsort без `sorted()` и `list.sort()`, сортировка на месте

Некорректный ввод — исключение (`TypeError`, `ValueError`).

Куча как на лекции: min-heap, узел меньше детей. Heapsort для
возрастания собирает max-heap, чтобы максимум уезжал в конец.

## Как запустить тесты

Команды выполнять из **корня репозитория**.

```bash
python -m unittest discover homework_7
python -m unittest discover homework_7 -v
```

По задачам:

```bash
python -m unittest homework_7.makeheap.test_makeheap
python -m unittest homework_7.kth.test_kth
python -m unittest homework_7.heapsort.test_heapsort
```

Ожидаемый результат: `Ran 29 tests` => `OK`.

Замеры времени:

```bash
python -m homework_7.makeheap.solution
python -m homework_7.heapsort.solution
```

Для сравнения heapsort с mergesort в репозитории должен быть
`homework_6`.

## Задачи

| Папка | Задача | Кратко |
| ----- | ------ | ------ |
| [makeheap/](makeheap/) | Makeheap | N insert vs спуск снизу, доказательство O(N) |
| [kth/](kth/) | K-th minheap | k-й максимум, своя куча и heapq |
| [heapsort/](heapsort/) | Heapsort | inplace, сравнение с merge и sorted |
