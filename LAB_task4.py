import time
import matplotlib.pyplot as plt
import math


# ---------------- T(n) = T(n/2) + n ----------------

calls_1 = 0
def recurrence1(n):
    global calls_1
    calls_1 += 1
    if n <= 1:
        return 1
    return recurrence1(n // 2) + n


# ---------------- T(n) = 2T(n/2) + n ----------------

calls_2 = 0
def recurrence2(n):
    global calls_2
    calls_2 += 1
    if n <= 1:
        return 1
    return recurrence2(n // 2) + recurrence2(n // 2) + n


# ---------------- INPUTS ----------------

inputs = [8, 16, 32, 64]

calls1_list = []
time1_list = []
space1_list = []

calls2_list = []
time2_list = []
space2_list = []


print("Task 4: Recurrence Analysis\n")
print("Recurrence\t\tInput\tCalls\tTime\t\tSpace (log n)")

for n in inputs:

    # -------- Recurrence 1 --------
    calls_1 = 0
    start = time.time()
    recurrence1(n)
    t1 = time.time() - start

    calls1_list.append(calls_1)
    time1_list.append(t1)

    # Space = recursion depth ≈ log2(n)
    depth = int(math.log2(n))
    space1_list.append(depth)

    print(f"T(n)=T(n/2)+n\t{n}\t{calls_1}\t{t1:.6f}\t{depth}")


    # -------- Recurrence 2 --------
    calls_2 = 0
    start = time.time()
    recurrence2(n)
    t2 = time.time() - start

    calls2_list.append(calls_2)
    time2_list.append(t2)

    space2_list.append(depth)

    print(f"T(n)=2T(n/2)+n\t{n}\t{calls_2}\t{t2:.6f}\t{depth}")

    print("-" * 80)


# ---------------- CALLS GRAPH ----------------

plt.figure()
plt.plot(inputs, calls1_list, marker='o', label="T(n) = T(n/2) + n")
plt.plot(inputs, calls2_list, marker='o', label="T(n) = 2T(n/2) + n")
plt.xlabel("Input Size (n)")
plt.ylabel("Number of Recursive Calls")
plt.title("Recursive Calls Comparison")
plt.legend()
plt.grid(True)
plt.show()


# ---------------- TIME GRAPH ----------------

plt.figure()
plt.plot(inputs, time1_list, marker='o', label="T(n) = T(n/2) + n")
plt.plot(inputs, time2_list, marker='o', label="T(n) = 2T(n/2) + n")
plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (seconds)")
plt.title("Execution Time Comparison")
plt.legend()
plt.grid(True)
plt.show()


# ---------------- SPACE GRAPH ----------------

plt.figure()
plt.plot(inputs, space1_list, marker='o', label="Space for T(n)=T(n/2)+n")
plt.plot(inputs, space2_list, marker='o', label="Space for T(n)=2T(n/2)+n")
plt.xlabel("Input Size (n)")
plt.ylabel("Recursion Depth (log n)")
plt.title("Space Complexity Comparison")
plt.legend()
plt.grid(True)
plt.show()
