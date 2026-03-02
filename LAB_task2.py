from memory_profiler import memory_usage
from multiprocessing import freeze_support
import time
import matplotlib.pyplot as plt


# ---------------- SEARCH ALGORITHMS ----------------

def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


def binary_search(arr, key):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# ---------------- PERFORMANCE MEASUREMENT ----------------

def measure_performance(func, arr, key):
    start_time = time.time()

    mem_usage = memory_usage(
        (func, (arr, key)),
        interval=0.1
    )

    end_time = time.time()

    execution_time = end_time - start_time
    memory_used = max(mem_usage) - min(mem_usage)

    return execution_time, memory_used



if __name__ == "__main__":
    freeze_support()  

    sizes = [10, 50, 100, 200]

    linear_time = []
    linear_memory = []

    binary_time = []
    binary_memory = []

    for n in sizes:
        arr = list(range(n))

        # Worst case: element not present
        t, m = measure_performance(linear_search, arr, -1)
        linear_time.append(t)
        linear_memory.append(m)

        t2, m2 = measure_performance(binary_search, arr, -1)
        binary_time.append(t2)
        binary_memory.append(m2)

        print(f"\nInput Size: {n}")
        print(f"Linear Search  -> Time: {t:.6f} sec | Memory: {m:.6f} MiB")
        print(f"Binary Search  -> Time: {t2:.6f} sec | Memory: {m2:.6f} MiB")


    # ---------------- TIME GRAPH ----------------
    plt.figure()
    plt.plot(sizes, linear_time, marker='o', label="Linear Search O(n)")
    plt.plot(sizes, binary_time, marker='o', label="Binary Search O(log n)")
    plt.xlabel("Input Size")
    plt.ylabel("Execution Time (seconds)")
    plt.title("Time Complexity Comparison")
    plt.legend()
    plt.grid(True)
    plt.show()


    # ---------------- MEMORY GRAPH ----------------
    plt.figure()
    plt.plot(sizes, linear_memory, marker='o', label="Linear Search Space")
    plt.plot(sizes, binary_memory, marker='o', label="Binary Search Space")
    plt.xlabel("Input Size")
    plt.ylabel("Memory Usage (MiB)")
    plt.title("Space Complexity Comparison (Measured)")
    plt.legend()
    plt.grid(True)
    plt.show()
