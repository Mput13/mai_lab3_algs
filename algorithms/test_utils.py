from sort import bubble_sort, quick_sort, counting_sort, radix_sort, bucket_sort, heap_sort
from utils import rand_int_array, nearly_sorted, many_duplicates, reverse_sorted, rand_float_array, benchmark_sorts, \
    timeit_once


def test_generators():
    print("=== Test case generators ===")
    arr1 = rand_int_array(5, 1, 10, seed=42)
    print(f"rand_int_array(5, 1, 10, seed=42): {arr1}")

    arr2 = rand_int_array(5, 1, 10, distinct=True, seed=42)
    print(f"rand_int_array(5, 1, 10, distinct=True, seed=42): {arr2}")

    arr3 = nearly_sorted(8, 3, seed=42)
    print(f"nearly_sorted(8, 3, seed=42): {arr3}")

    arr4 = many_duplicates(10, k_unique=3, seed=42)
    print(f"many_duplicates(10, k_unique=3, seed=42): {arr4}")

    arr5 = reverse_sorted(6)
    print(f"reverse_sorted(6): {arr5}")

    arr6 = rand_float_array(4, 0.0, 1.0, seed=42)
    print(f"rand_float_array(4, 0.0, 1.0, seed=42): {[f'{x:.3f}' for x in arr6]}")


def test_benchmark():
    print("\n=== Benchmark ===")
    arrays_medium = {
        'random_500': rand_int_array(500, 1, 1000, seed=42),
        'sorted_500': list(range(500)),
        'reverse_500': reverse_sorted(500),
        'nearly_sorted_500': nearly_sorted(500, 25, seed=42),
        'many_dups_500': many_duplicates(500, k_unique=10, seed=42)
    }

    algos = {
        'bubble_sort': bubble_sort,
        'quick_sort': quick_sort,
        'counting_sort': counting_sort,
        'radix_sort': radix_sort,
        'heap_sort': heap_sort
    }

    results = benchmark_sorts(arrays_medium, algos)
    print("INT (n=500)")
    for algo_name, algo_results in results.items():
        print(algo_name)
        for array_name, time_taken in algo_results.items():
            print(f"  {array_name}: {time_taken:.6f}")

    arrays_large_random = {
        'random_2k': rand_int_array(2000, 1, 5000, seed=42)
    }
    arrays_large_sorted = {
        'sorted_2k': list(range(2000)),
        'reverse_2k': reverse_sorted(2000)
    }

    algos_fast = {
        'quick_sort': quick_sort,
        'counting_sort': counting_sort,
        'radix_sort': radix_sort,
        'heap_sort': heap_sort
    }

    algos_safe = {
        'counting_sort': counting_sort,
        'radix_sort': radix_sort,
        'heap_sort': heap_sort
    }

    results_large = benchmark_sorts(arrays_large_random, algos_fast)
    print("\nINT (n=2000) random")
    for algo_name, algo_results in results_large.items():
        print(algo_name)
        for array_name, time_taken in algo_results.items():
            print(f"  {array_name}: {time_taken:.6f}")

    results_large_sorted = benchmark_sorts(arrays_large_sorted, algos_safe)
    print("\nINT (n=2000) sorted+reverse (quick_sort skipped)")
    for algo_name, algo_results in results_large_sorted.items():
        print(algo_name)
        for array_name, time_taken in algo_results.items():
            print(f"  {array_name}: {time_taken:.6f}")

    float_arrays = {
        'float_500': rand_float_array(500, 0.0, 1.0, seed=42),
        'float_2k': rand_float_array(2000, 0.0, 1.0, seed=42)
    }
    float_algos = {
        'bucket_sort': bucket_sort
    }
    float_results = benchmark_sorts(float_arrays, float_algos)
    print("\nFLOAT (bucket_sort)")
    for algo_name, algo_results in float_results.items():
        print(algo_name)
        for array_name, time_taken in algo_results.items():
            print(f"  {array_name}: {time_taken:.6f}")


if __name__ == "__main__":
    test_generators()
    test_benchmark()
    print("\nAll tests completed!")
