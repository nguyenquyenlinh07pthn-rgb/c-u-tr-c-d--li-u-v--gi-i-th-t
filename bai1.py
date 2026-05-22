def has_duplicates_v1(arr):
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] == arr[j]:
                return True
    return False

def has_duplicates_v2(arr):
    seen = set()
    for item in arr:
        if item in seen:
            return True
        seen.add(item)
    return False

import time
arr = list(range(10000))
arr.append(5000)
#cách 1
start_time = time.time()
result1 = has_duplicates_v1(arr)
time1 = time.time() - start_time
print(f"Cách 1: {time1:.4f} giây")

#cách 2
start_time = time.time()
result2 = has_duplicates_v2(arr)
time2 = time.time() - start_time
print(f"Cách 2: {time2:.4f} giây")