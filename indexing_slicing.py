import numpy as np

array = np.array([10, 20, 30, 40, 50, 60])

print(f"Mảng ban đầu: {array}")
print(f"Phần tử đầu tiên: {array[0]}")
print(f"Phần tử cuối cùng: {array[-1]}")
print(f"Phần tử trong khoảng: 1:4 {array[1:4]}")
print(f"Lấy theo bước nhảy 2: {array[::2]}")

print(f"Danh sách các phần tử lớn hơn 30: {array[array > 30]}")