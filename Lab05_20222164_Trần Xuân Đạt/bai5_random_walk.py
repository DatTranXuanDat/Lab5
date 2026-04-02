import numpy as np
import matplotlib.pyplot as plt

# Thiết lập seed để kết quả ngẫu nhiên giống nhau mỗi lần chạy (dễ kiểm tra)
np.random.seed(42)

# 1. Tạo 100 bước ngẫu nhiên: Mỗi bước nhận giá trị -1 hoặc 1
steps = np.random.choice([-1, 1], size=100)

# 2. Tính vị trí sau mỗi bước bằng tổng tích lũy (Cumulative Sum)
# Ví dụ: bước [1, -1, 1] -> vị trí [1, 0, 1]
walk = np.cumsum(steps)

# 3. In 10 giá trị đầu tiên của dãy vị trí
print("--- Kết quả mô phỏng ---")
print(f"10 vị trí đầu tiên: {walk[:10]}")

# 5. Thông tin về vị trí cuối cùng, lớn nhất và nhỏ nhất
print(f"Vị trí cuối cùng: {walk[-1]}")
print(f"Vị trí lớn nhất đạt được: {np.max(walk)}")
print(f"Vị trí nhỏ nhất đạt được: {np.min(walk)}")

# 4. Vẽ đồ thị Random Walk
plt.figure(figsize=(10, 5))
plt.plot(walk, label="Lộ trình di chuyển", color='teal', linewidth=1.5)

# Thêm đường kẻ ngang tại vị trí 0 để dễ quan sát
plt.axhline(0, color='red', linestyle='--', alpha=0.6, label="Vị trí xuất phát")

plt.title("Mô phỏng Random Walk 1 chiều (100 bước)")
plt.xlabel("Số bước đã đi")
plt.ylabel("Vị trí (Khoảng cách so với gốc)")
plt.legend()
plt.grid(True, linestyle=':', alpha=0.7)
plt.show()