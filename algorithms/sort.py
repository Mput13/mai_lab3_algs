def bubble_sort(a: list[int]) -> list[int]:
    """
    Сортировка пузырьком.
    Время: O(n²) в худшем случае, O(n) в лучшем (уже отсортирован).
    """
    arr = a.copy()
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def quick_sort(a: list[int]) -> list[int]:
    """
    Быстрая сортировка (Quick Sort).
    Время: O(n log n) в среднем, O(n²) в худшем случае.
    """
    if len(a) <= 1:
        return a.copy()
    arr = a.copy()
    def partition(low: int, high: int) -> int:
        """Разделение массива относительно опорного элемента."""
        pivot = arr[high]
        i = low - 1
        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1
    def _quick_sort(low: int, high: int) -> None:
        """Рекурсивная функция быстрой сортировки."""
        if low < high:
            pi = partition(low, high)
            _quick_sort(low, pi - 1)
            _quick_sort(pi + 1, high)
    _quick_sort(0, len(arr) - 1)
    return arr


def counting_sort(a: list[int]) -> list[int]:
    """
    Сортировка подсчётом (Counting Sort).
    Время: O(n + k), где k - диапазон значений.
    Работает только с неотрицательными целыми числами.
    """
    if len(a) == 0:
        return []
    arr = a.copy()
    min_val = min(arr)
    max_val = max(arr)
    # Если есть отрицательные числа, нормализуем
    if min_val < 0:
        offset = -min_val
        arr = [x + offset for x in arr]
        max_val = max(arr)
    else:
        offset = 0
    # Создаём массив подсчёта
    count = [0] * (max_val + 1)
    # Подсчитываем частоту каждого элемента
    for num in arr:
        count[num] += 1
    # Формируем отсортированный массив
    result = []
    for i in range(len(count)):
        result.extend([i - offset] * count[i])
    return result


def radix_sort(a: list[int], base: int = 10) -> list[int]:
    """
    Поразрядная сортировка (Radix Sort).
    Время: O(d * (n + k)), где d - количество разрядов, k - основание системы счисления.
    """
    if len(a) == 0:
        return []
    arr = a.copy()
    # Обрабатываем отрицательные числа
    min_val = min(arr)
    if min_val < 0:
        offset = -min_val
        arr = [x + offset for x in arr]
    else:
        offset = 0
    # Находим максимальное количество разрядов
    max_val = max(arr)
    max_digits = 0
    while max_val > 0:
        max_digits += 1
        max_val //= base
    # Сортировка по каждому разряду
    for digit_pos in range(max_digits):
        # Создаём корзины для каждой цифры
        buckets = [[] for _ in range(base)]
        # Распределяем числа по корзинам
        for num in arr:
            digit = (num // (base ** digit_pos)) % base
            buckets[digit].append(num)
        # Собираем числа обратно в массив
        arr = []
        for bucket in buckets:
            arr.extend(bucket)
    # Возвращаем нормализованные значения
    if offset > 0:
        arr = [x - offset for x in arr]
    return arr


def bucket_sort(a: list[float], buckets: int | None = None) -> list[float]:
    """
    Блочная сортировка (Bucket Sort).
    Время: O(n) в среднем случае, O(n²) в худшем.
    По умолчанию работает с float в диапазоне [0, 1).
    Если числа вне этого диапазона, выполняется нормализация.
    """
    if len(a) == 0:
        return []
    arr = a.copy()
    # Определяем количество корзин
    if buckets is None:
        buckets = len(arr)
    # Находим минимальное и максимальное значение для нормализации
    min_val = min(arr)
    max_val = max(arr)
    # Нормализуем значения в диапазон [0, 1)
    if min_val < 0 or max_val >= 1:
        if min_val == max_val:
            return arr  # Все элементы одинаковые
        normalized = [(x - min_val) / (max_val - min_val + 1e-10) for x in arr]
    else:
        normalized = arr
    # Создаём корзины
    bucket_list = [[] for _ in range(buckets)]
    # Распределяем элементы по корзинам
    for num in normalized:
        bucket_index = int(num * buckets)
        # Обрабатываем случай, когда num == 1.0
        if bucket_index >= buckets:
            bucket_index = buckets - 1
        bucket_list[bucket_index].append(num)
    # Сортируем каждую корзину (используем bubble_sort для каждой корзины)
    for bucket in bucket_list:
        if len(bucket) > 1:
            # Простая сортировка вставками для корзины
            for i in range(1, len(bucket)):
                key = bucket[i]
                j = i - 1
                while j >= 0 and bucket[j] > key:
                    bucket[j + 1] = bucket[j]
                    j -= 1
                bucket[j + 1] = key
    # Объединяем корзины
    result = []
    for bucket in bucket_list:
        result.extend(bucket)
    # Денормализуем значения обратно
    if min_val < 0 or max_val >= 1:
        result = [x * (max_val - min_val + 1e-10) + min_val for x in result]
    return result


def heap_sort(a: list[int]) -> list[int]:
    """
    Пирамидальная сортировка (Heap Sort).
    Время: O(n log n) во всех случаях.
    """
    if len(a) <= 1:
        return a.copy()
    arr = a.copy()
    n = len(arr)
    def heapify(arr: list[int], n: int, i: int) -> None:
        """Преобразует поддерево в кучу с корнем в индексе i."""
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        # Если левый дочерний элемент больше корня
        if left < n and arr[left] > arr[largest]:
            largest = left
        # Если правый дочерний элемент больше корня
        if right < n and arr[right] > arr[largest]:
            largest = right
        # Если наибольший элемент не корень
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            # Рекурсивно применяем heapify к поддереву
            heapify(arr, n, largest)
    # Построение кучи (перегруппировка массива)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    # Извлекаем элементы из кучи по одному
    for i in range(n - 1, 0, -1):
        # Перемещаем текущий корень в конец
        arr[0], arr[i] = arr[i], arr[0]
        # Вызываем heapify на уменьшенной куче
        heapify(arr, i, 0)
    return arr