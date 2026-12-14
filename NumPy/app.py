import numpy as np
import time

# # arr = np.array([[2, 4, 6, 8, 10], [1, 3, 5, 7, 9]])
# # print(arr.shape)
# # print(arr.ndim)
# # print(arr.dtype)

# # array = [1, 2, 3, 4, 5]
# # startTime = time.time()
# # arraySum = []
# # # arraySum = array + 1
# # for i in array:
# #     arraySum.append(i + 1)
# # endTime = time.time()
# # finalTime = endTime - startTime
# # print(f"Execution time: {finalTime} seconds")

# # array2 = np.array([1, 2, 3, 4, 5])
# # startTime = time.time()
# # array2sum = array2 + 1
# # endTime = time.time()
# # finalTime = endTime - startTime
# # print(f"Execution time for array2: {finalTime} seconds")

# # print("This is for GitHub!")


# import time
# import numpy as np

# arr = np.array([[2, 4, 6, 8, 10], [1, 3, 5, 7, 9]])
# print(arr.shape)
# print(arr.ndim)
# print(arr.dtype)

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

# print("This is for GitHub!")


# Operation time on List
test_list = list(range(1_000_000))
list_result = []
startTime = time.time()
for num in test_list:
    list_result.append(num + 1)
endTime = time.time()
print(f"The operation on List took: {endTime - startTime}")

# Operation time on NumPy List
test_Nplist = np.arange(1_000_000)
startTime = time.time()
np_result = test_Nplist + 1
endTime = time.time()
print(f"The operation on NumPy List took: {endTime - startTime}")
