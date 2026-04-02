import numpy as np

# Khởi tạo hai ma trận A và B
A = np.array([
    [2, 1],
    [1, 3]
])

B = np.array([
    [4, 2],
    [1, 5]
])

# 1. Tính A + B
print("1. A + B =\n", A + B)

# 2. Tính A - B
print("\n2. A - B =\n", A - B)

# 3. Tính tích ma trận A @ B (Phép nhân ma trận theo quy tắc hàng nhân cột)
print("\n3. A @ B =\n", A @ B)

# 4. Tính định thức của ma trận A
det_A = np.linalg.det(A)
print(f"\n4. det(A) = {det_A:.2f}")

# 5. Tính ma trận nghịch đảo của A
if det_A != 0:
    inv_A = np.linalg.inv(A)
    print("5. Ma trận nghịch đảo A^-1 =\n", inv_A)
else:
    print("5. Ma trận A không khả nghịch.")

# 6. Giải hệ phương trình: 2x + y = 5 và x + 3y = 7
# Hệ có dạng A * X = b với b = [5, 7]
b = np.array([5, 7])
solution = np.linalg.solve(A, b)
print(f"\n6. Nghiệm của hệ phương trình: x = {solution[0]}, y = {solution[1]}")

