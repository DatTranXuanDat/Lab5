import numpy as np

# Ma trận số lượng (3 loại sản phẩm x 4 ngày)
# Hàng 1: SP1, Hàng 2: SP2, Hàng 3: SP3
quantity = np.array([
    [10, 12, 9, 14],
    [5, 7, 8, 6],
    [20, 18, 25, 22]
])

# Mảng giá của 3 loại sản phẩm
price = np.array([15000, 25000, 10000])

# 1. Tính doanh thu của từng sản phẩm theo từng ngày
# Sử dụng reshape(3, 1) để biến price thành cột dọc (3x1) 
# Sau đó Broadcasting sẽ nhân giá vào từng cột tương ứng của ma trận quantity (3x4)
revenue = quantity * price.reshape(3, 1)
print("--- 1. Doanh thu từng sản phẩm theo ngày ---")
print(revenue)

# 2. Tính tổng doanh thu của từng sản phẩm (Tổng theo hàng ngang)
sum_product = np.sum(revenue, axis=1)
print(f"\n2. Tổng doanh thu từng sản phẩm: {sum_product}")

# 3. Tính tổng doanh thu của từng ngày (Tổng theo cột dọc)
sum_day = np.sum(revenue, axis=0)
print(f"3. Tổng doanh thu từng ngày: {sum_day}")

# 4. Tìm ngày có doanh thu cao nhất
# Cộng 1 vào kết quả argmax vì chỉ số mảng bắt đầu từ 0
best_day = np.argmax(sum_day) + 1
print(f"4. Ngày có doanh thu cao nhất: Ngày {best_day} (với {np.max(sum_day)} VNĐ)")

# 5. Tính tỷ trọng doanh thu của từng sản phẩm trong toàn bộ doanh thu
total_revenue = np.sum(sum_product)
ratio = (sum_product / total_revenue) * 100
print(f"\n5. Tỷ trọng doanh thu từng sản phẩm: {np.round(ratio, 2)} %")