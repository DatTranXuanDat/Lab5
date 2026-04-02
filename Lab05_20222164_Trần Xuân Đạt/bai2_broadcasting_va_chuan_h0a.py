import numpy as np

# Khởi tạo ma trận điểm (5 sinh viên x 4 môn học)
scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])

# 1. Tính vector trung bình từng môn (Cột - axis=0)
mean_col = np.mean(scores, axis=0)
print("1. Vector trung bình từng môn (mean_col):")
print(mean_col)
print("-" * 40)

# 2. Tính vector độ lệch chuẩn từng môn (Cột - axis=0)
std_col = np.std(scores, axis=0)
print("2. Vector độ lệch chuẩn từng môn (std_col):")
print(std_col.round(4))
print("-" * 40)

# 3. Chuẩn hóa toàn bộ ma trận bằng Broadcasting
# Phép toán: (Ma trận 5x4 - Vector 1x4) / Vector 1x4
z_scores = (scores - mean_col) / std_col

# 4. In ma trận đã chuẩn hóa (làm tròn 2 chữ số)
print("3 & 4. Ma trận sau khi chuẩn hóa Z-score:")
print(np.round(z_scores, 2))
print("-" * 40)

# 5. Kiểm tra lại trung bình các cột (Phải xấp xỉ bằng 0)
print("5. Kiểm tra TB các cột sau chuẩn hóa (kỳ vọng ~ 0):")
print(np.mean(z_scores, axis=0).round(5))