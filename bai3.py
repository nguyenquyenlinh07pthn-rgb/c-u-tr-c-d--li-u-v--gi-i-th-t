def sum_to_n(n):
    #base case
    if n == 1:
        return 1
    #recursive case
    return n + sum_to_n(n - 1)
print(sum_to_n(5))
#vd
#tính sum 1+2+..+n
#giải
#sum_to_n(1) = 1
#sum_to_n(5) = 5 + sum_to_n(4)
#sum_to_n(4) = 4 + sum_to_n(3)
#....cho tới base case

#call stack - gọi lại các frame - gọi lại chính nó - giai thừa
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
print(factorial(3))

#stack overflow - gọi kh dừng
#đệ quy - hàm gọi lại chính nó - giải quyết bài toán bằng cách chia nhỏ thành các bài toán con

#binary search - phiên bản lặp (itertive) - chia đôi để trị - mỗi vòng lặp khoản tìm kiếm sẽ giảm đi 1 nửa 
            #ý tưởng là sắp xếp mảng trước -
            #  sau đó tìm kiếm phần tử bằng cách so sánh với phần tử ở giữa 
            # - nếu phần tử ở giữa nhỏ hơn phần tử cần tìm thì tiếp tục tìm kiếm ở nửa bên phải, 
            # ngược lại thì tìm kiếm ở nửa bên trái -
            #  nếu phần tử ở giữa bằng phần tử cần tìm thì trả về vị trí của phần tử đó 
            # - nếu không tìm thấy thì trả về -1
def binary_search_iterative(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
    #binary search - phiên bản đệ quy
#ý tưởng tương tự như phiên bản lặp nhưng sử dụng đệ quy để chia nhỏ bài toán thành các bài toán con
def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1
    mid = left + (right - left) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)