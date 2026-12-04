from concurrent.futures import ProcessPoolExecutor
from time import perf_counter

values = [10_000_000, 20_000_000, 30_000_000, 40_000_000]


def transform(value):
    return sum(i * i for i in range(value))


if __name__ == "__main__":
    start = perf_counter()
    sequential_results = [transform(value) for value in values]
    sequential_time = perf_counter() - start

    start = perf_counter()
    with ProcessPoolExecutor(max_workers=8) as executor:
        multiprocessing_results = list(executor.map(transform, values))
    multiprocessing_time = perf_counter() - start

    print(f"Sequential time: {sequential_time:.2f} seconds")
    print(f"Multiprocessing time: {multiprocessing_time:.2f} seconds")
    print(f"Results match: {sequential_results == multiprocessing_results}")