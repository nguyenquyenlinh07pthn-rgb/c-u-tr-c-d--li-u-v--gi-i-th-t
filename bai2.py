import time
def tow_sum_v1(arr, target):
    """Cách 1: Thử mọi cặp"""
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] + arr[j] == target:
                return (i,j)
    return None
arr1 = [2, 7, 11, 15]
target1 = 9
start = time.time()
result1 = tow_sum_v1(arr1, target1)
end = time.time()
print(f"Kết quả: {result1}")
print(f"Thời gian thực hiện: {end - start} giây")

def tow_sum_v2(arr, target):
    """Cách 2: Sử dụng dictionary để lưu chỉ số"""
    seen = {}
    for i in range(len(arr)):
        complement = target - arr[i]
        if complement in seen:
            return (seen[complement], i)
        seen[arr[i]] = i
    return None
arr2 = [2, 7, 11, 15]
target2 = 9
start = time.time()
result2 = tow_sum_v2(arr2, target2)
end = time.time()
print(f"Kết quả: {result2}")
print(f"Thời gian thực hiện: {end - start} giây")