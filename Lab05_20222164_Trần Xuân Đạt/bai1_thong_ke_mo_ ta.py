import numpy as np

# Khởi tạo ma trận điểm (5 sinh viên x 4 môn học)
scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])

# 1. In ma trận điểm
print("--- 1. Ma trận điểm ---")
print(scores)

# 2. Tính điểm trung bình của toàn bộ ma trận
print(f"\n2. Điểm trung bình toàn bộ: {np.mean(scores):.2f}")

# 3. Tính điểm trung bình theo từng sinh viên (tính theo hàng ngang)
print(f"3. Điểm trung bình từng sinh viên: {np.mean(scores, axis=1)}")

# 4. Tính điểm trung bình theo từng môn (tính theo cột dọc)
print(f"4. Điểm trung bình từng môn: {np.mean(scores, axis=0)}")

# 5. Tìm điểm cao nhất và thấp nhất
print(f"5. Điểm cao nhất: {np.max(scores)} | Điểm thấp nhất: {np.min(scores)}")

# 6. Tính độ lệch chuẩn theo từng môn
# Độ lệch chuẩn càng thấp, điểm số môn đó càng đồng đều
print(f"6. Độ lệch chuẩn từng môn: {np.std(scores, axis=0).round(2)}")

# 7. Xác định sinh viên có điểm trung bình cao nhất
avg_students = np.mean(scores, axis=1)
best_student_idx = np.argmax(avg_students)
print(f"7. Sinh viên có điểm TB cao nhất là SV thứ: {best_student_idx} (với {avg_students[best_student_idx]:.2f} điểm)")