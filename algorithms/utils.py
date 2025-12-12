import random
import time
from typing import Callable


def rand_int_array(n: int, lo: int, hi: int, *, distinct: bool = False, seed: int | None = None) -> list[int]:
    if seed is not None:
        random.seed(seed)
    if distinct:
        if hi - lo + 1 < n:
            raise ValueError(f"Невозможно сгенерировать {n} уникальных чисел в диапазоне [{lo}, {hi}]")
        return random.sample(range(lo, hi + 1), n)
    else:
        return [random.randint(lo, hi) for i in range(n)]


def nearly_sorted(n: int, swaps: int, *, seed: int | None = None) -> list[int]:
    if seed is not None:
        random.seed(seed)
    arr = list(range(n))
    for i in range(min(swaps, n * (n - 1) // 2)):
        i, j = random.sample(range(n), 2)
        arr[i], arr[j] = arr[j], arr[i]

    return arr


def many_duplicates(n: int, k_unique: int = 5, *, seed: int | None = None) -> list[int]:
    if seed is not None:
        random.seed(seed)
    if k_unique > n:
        k_unique = n
    unique_values = random.sample(range(n), k_unique)
    return [random.choice(unique_values) for i in range(n)]


def reverse_sorted(n: int) -> list[int]:
    return list(range(n - 1, -1, -1))


def rand_float_array(n: int, lo: float = 0.0, hi: float = 1.0, *, seed: int | None = None) -> list[float]:
    if seed is not None:
        random.seed(seed)
    return [random.uniform(lo, hi) for i in range(n)]


def timeit_once(func, *args, **kwargs) -> float:
    start_time = time.perf_counter()
    func(*args, **kwargs)
    end_time = time.perf_counter()
    return end_time - start_time


def benchmark_sorts(arrays: dict[str, list], algos: dict[str, Callable]) -> dict[str, dict[str, float]]:
    results = {}
    for algo_name, algo_func in algos.items():
        results[algo_name] = {}
        for array_name, array in arrays.items():
            test_array = array.copy()
            execution_time = timeit_once(algo_func, test_array)
            results[algo_name][array_name] = execution_time
    return results
