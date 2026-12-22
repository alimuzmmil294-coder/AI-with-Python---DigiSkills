"""Compare a Python loop with NumPy's vectorized addition."""

import time

import numpy as np

# Uncomment this block to inspect a two-dimensional array:
# arr = np.array([[2, 4, 6, 8, 10], [1, 3, 5, 7, 9]])
# print(arr.shape)
# print(arr.ndim)
# print(arr.dtype)

# Uncomment this block to compare a Python list with a NumPy array:
# py_list = list(range(1_000_000))
# start_time = time.perf_counter()
# list_sum = [x + 1 for x in py_list]
# end_time = time.perf_counter()
# print(f"Execution time for list: {end_time - start_time:.6f} seconds")

# np_array = np.arange(1_000_000)
# start_time = time.perf_counter()
# np_array_sum = np_array + 1
# end_time = time.perf_counter()
# print(f"Execution time for NumPy array: {end_time - start_time:.6f} seconds")

# print("NumPy comparison complete.")


test_list = list(range(1_000_000))
list_result = []
start_time = time.perf_counter()
for num in test_list:
    list_result.append(num + 1)
print(f"The operation on a Python list took: {time.perf_counter() - start_time:.6f}s")

test_np_array = np.arange(1_000_000)
start_time = time.perf_counter()
# NumPy applies the operation to every element in one vectorized step.
np_result = test_np_array + 1
print(f"The operation on a NumPy array took: {time.perf_counter() - start_time:.6f}s")
