import timeit
import random

def insertion_sort(data):
    lst = data[:]
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and lst[j] > key:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst

def merge_sort(data):
    if len(data) <= 1:
        return data
    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])
    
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

def compare_algorithms():
    sizes = [1000, 5000, 10000]
    for size in sizes:
        test_data = [random.randint(0, size) for _ in range(size)]
        
        time_insertion = timeit.timeit(lambda: insertion_sort(test_data), number=1)
        time_merge = timeit.timeit(lambda: merge_sort(test_data), number=1)
        time_timsort = timeit.timeit(lambda: sorted(test_data), number=1)
        
        print(f"Size: {size}")
        print(f"Insertion Sort: {time_insertion:.5f}s")
        print(f"Merge Sort: {time_merge:.5f}s")
        print(f"Timsort (built-in): {time_timsort:.5f}s")
        print("-" * 30)

if __name__ == "__main__":
    compare_algorithms()