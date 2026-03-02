import time
import matplotlib.pyplot as plt
import sys

# ---------------- FACTORIAL ----------------

fact_calls = 0
def factorial(n):
    global fact_calls
    fact_calls += 1
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


# ---------------- FIBONACCI RECURSIVE ----------------

fib_rec_calls = 0
def fib_recursive(n):
    global fib_rec_calls
    fib_rec_calls += 1
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


# ---------------- FIBONACCI DP ----------------

fib_dp_calls = 0
def fib_dp(n):
    global fib_dp_calls
    fib_dp_calls += 1
    if n <= 1:
        return n
    dp = [0, 1]
    for i in range(2, n + 1):
        dp.append(dp[i - 1] + dp[i - 2])
    return dp[n]


# ---------------- INPUTS ----------------

inputs = [5, 10, 15]

fact_calls_list = []
fact_time_list = []
fact_space_list = []

fib_rec_calls_list = []
fib_rec_time_list = []
fib_rec_space_list = []

fib_dp_calls_list = []
fib_dp_time_list = []
fib_dp_space_list = []

print("Task 3: Recursion vs Optimized Comparison\n")
print("Algorithm\tInput\tCalls\tTime\t\tSpace (approx stack/list size)")

for n in inputs:

    # -------- Factorial --------
    fact_calls = 0
    start = time.time()
    factorial(n)
    fact_time = time.time() - start

    fact_calls_list.append(fact_calls)
    fact_time_list.append(fact_time)

    # Recursive stack depth ~ n
    fact_space_list.append(n)

    print(f"Factorial\t{n}\t{fact_calls}\t{fact_time:.6f}\t{n}")


    # -------- Fibonacci Recursive --------
    fib_rec_calls = 0
    start = time.time()
    fib_recursive(n)
    fib_rec_time = time.time() - start

    fib_rec_calls_list.append(fib_rec_calls)
    fib_rec_time_list.append(fib_rec_time)

    # Stack depth ~ n
    fib_rec_space_list.append(n)

    print(f"Fib Recursive\t{n}\t{fib_rec_calls}\t{fib_rec_time:.6f}\t{n}")


    # -------- Fibonacci DP --------
    fib_dp_calls = 0
    start = time.time()
    fib_dp(n)
    fib_dp_time = time.time() - start

    fib_dp_calls_list.append(fib_dp_calls)
    fib_dp_time_list.append(fib_dp_time)

    # DP list size ~ n
    fib_dp_space_list.append(n)

    print(f"Fib DP\t\t{n}\t{fib_dp_calls}\t{fib_dp_time:.6f}\t{n}")

    print("-" * 70)


# ---------------- FUNCTION CALL GRAPH ----------------

plt.figure()
plt.plot(inputs, fact_calls_list, label="Factorial Calls")
plt.plot(inputs, fib_rec_calls_list, label="Fibonacci Recursive Calls")
plt.plot(inputs, fib_dp_calls_list, label="Fibonacci DP Calls")
plt.xlabel("Input Size (n)")
plt.ylabel("Number of Function Calls")
plt.title("Function Calls Comparison")
plt.legend()
plt.grid(True)
plt.show()


# ---------------- EXECUTION TIME GRAPH ----------------

plt.figure()
plt.plot(inputs, fact_time_list, label="Factorial Time")
plt.plot(inputs, fib_rec_time_list, label="Fibonacci Recursive Time")
plt.plot(inputs, fib_dp_time_list, label="Fibonacci DP Time")
plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (seconds)")
plt.title("Execution Time Comparison")
plt.legend()
plt.grid(True)
plt.show()


# ---------------- SPACE COMPLEXITY GRAPH ----------------

plt.figure()
plt.plot(inputs, fact_space_list, label="Factorial Space O(n)")
plt.plot(inputs, fib_rec_space_list, label="Fib Recursive Space O(n)")
plt.plot(inputs, fib_dp_space_list, label="Fib DP Space O(n)")
plt.xlabel("Input Size (n)")
plt.ylabel("Space Usage (Stack depth / DP size)")
plt.title("Space Complexity Comparison")
plt.legend()
plt.grid(True)
plt.show()
