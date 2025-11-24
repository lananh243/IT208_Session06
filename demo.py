import numpy as np

array = [1, 2, 3, 4, 5]
print(f"List ban đầu: {array}")

# Chuyen doi 1 list thanh numpy array
convertADArray = np.array(array)
print(f"Numpy array\n {convertADArray}")

# Tao mang co cac phan tu la 0
zerosArray = np.zeros((3, 3))
print(f"Mang co cac phan tu la 0\n {zerosArray}")

# Tao mang co cac phan tu la 1
print(f"Mang co cac phan tu la 1\n {np.ones((3, 3))}")

# So chieu cua mang
print(f"So chieu cua mang: {np.ndim(convertADArray)}")

# Kiem tra kich thuoc cua tung chieu
print(f"Kich thuoc cua tung chieu: {convertADArray.shape}")

# Dem so phan tu trong mang
print(f"So phan tu trong mang: {convertADArray.size}")

# Kieu du lieu cua mang
print(f"Kieu du lieu cua mang: {convertADArray.dtype}")

# Chuyen doi kieu du lieu cua cac phan tu trong mang
convertType = convertADArray.astype('str')
print(f"Mang sau khi chuyen doi kieu du lieu: {convertType} ")