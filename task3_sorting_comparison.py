import random
import timeit

# Алгоритм сортування вставками
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

# Алгоритм сортування злиттям
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Генерація випадкового масиву
def generate_dataset(size):
    return [random.randint(0, 100000) for _ in range(size)]

# Обгортка для timeit   
def run_insertion(): 
    data = generate_dataset(1000)
    insertion_sort(data)

def run_merge():
    data = generate_dataset(1000)
    merge_sort(data)

def run_timsort():
    data = generate_dataset(1000)
    sorted(data)

# Вимірювання часу

def benchmark():
    print("Порівняння алгоритмів сортування на масиві з 1000 елементів:")
    insertion_time = timeit.timeit(run_insertion, number=10)
    merge_time = timeit.timeit(run_merge, number=10)
    timsort_time = timeit.timeit(run_timsort, number=10)

    print(f"Сортування вставками: {insertion_time:.4f} секунд")
    print(f"Сортування злиттям:   {merge_time:.4f} секунд")
    print(f"Timsort (вбудована sorted): {timsort_time:.4f} секунд")

if __name__ == "__main__":
    benchmark()

# To run the script, use the command line:
# python task3_sorting_comparison.py

