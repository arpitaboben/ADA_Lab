import time
import matplotlib.pyplot as plt
import tracemalloc

#time Complexity Functions

def constant_time(n):
    return n * 2


def linear_time(n):
    s = 0
    for i in range(n):
        s += i
    return s


def quadratic_time(n):
    s = 0
    for i in range(n):
        for j in range(n):
            s += i + j
    return s


def logarithmic_time(n):
    while n > 1:
        n //= 2


input_sizes = [10, 100, 500, 1000]


#Measuring Time
def measure_time(func, n):
    start = time.time()
    func(n)
    return time.time() - start


#Measuring Space
def measure_space(func, n):
    tracemalloc.start()
    func(n)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak  # peak memory usage


o1_time, on_time, on2_time, ologn_time = [], [], [], []
o1_space, on_space, on2_space, ologn_space = [], [], [], []


for n in input_sizes:
    o1_time.append(measure_time(constant_time, n))
    on_time.append(measure_time(linear_time, n))
    on2_time.append(measure_time(quadratic_time, n))
    ologn_time.append(measure_time(logarithmic_time, n))

    o1_space.append(measure_space(constant_time, n))
    on_space.append(measure_space(linear_time, n))
    on2_space.append(measure_space(quadratic_time, n))
    ologn_space.append(measure_space(logarithmic_time, n))


#Plotting Time Complexity
plt.figure()
plt.plot(input_sizes, o1_time, marker='o', label="O(1)")
plt.plot(input_sizes, on_time, marker='o', label="O(n)")
plt.plot(input_sizes, on2_time, marker='o', label="O(n²)")
plt.plot(input_sizes, ologn_time, marker='o', label="O(log n)")

plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (log scale)")
plt.title("Time Complexity Comparison")
plt.legend()
plt.yscale("log")
plt.grid(True)
plt.show()


#Plotting Space Complexity
plt.figure()
plt.plot(input_sizes, o1_space, marker='o', label="O(1)")
plt.plot(input_sizes, on_space, marker='o', label="O(n)")
plt.plot(input_sizes, on2_space, marker='o', label="O(n²)")
plt.plot(input_sizes, ologn_space, marker='o', label="O(log n)")

plt.xlabel("Input Size (n)")
plt.ylabel("Memory Usage (bytes)")
plt.title("Space Complexity Comparison")
plt.legend()
plt.grid(True)
plt.show()
