import numpy as np

# Dữ liệu ban đầu
stock = np.array([35, 8, 12, 5, 40, 18, 7, 22, 9, 15])
min_stock = np.array([20, 15, 15, 10, 25, 20, 12, 18, 12, 15])
price = np.array([30, 25, 28, 22, 35, 20, 18, 24, 19, 21])

# 1 & 2. Tính số lượng cần nhập thêm
need_import = np.maximum(min_stock - stock, 0)
print("Số lượng cần nhập:", need_import)

# 3. Chi phí nhập cho các mặt hàng thiếu
cost = need_import * price
print("\nChi phí từng mặt hàng:", cost)

# 4. Tổng chi phí
total_cost = cost.sum()
print("\nTổng chi phí nhập:", total_cost)

# 5. Phân loại trạng thái
status = np.where(stock < min_stock, "Thiếu hàng", "Đủ hàng")
print("\nTrạng thái:", status)

# 6. Top 3 mặt hàng thiếu nhiều nhất
top3_shortage = np.argsort(need_import)[::-1][:3]
print("\nTop 3 mặt hàng thiếu nhiều nhất:", top3_shortage)

# 7. Giới hạn nhập tối đa 20 đơn vị
limited_need = np.clip(need_import, 0, 20)
print("\nSố lượng nhập sau khi giới hạn:", limited_need)

# 8. Tính lại tổng chi phí sau khi giới hạn
limited_total_cost = (limited_need * price).sum()
print("\nTổng chi phí sau giới hạn:", limited_total_cost)

# 9. Nhận xét
print("\nNhận xét:")
if np.sum(need_import > 0) == 0:
    print("- Kho hàng đang ở trạng thái ổn định, không cần nhập thêm.")
else:
    print(f"- Có {np.sum(need_import > 0)} mặt hàng đang thiếu.")
    print("- Một số mặt hàng thiếu nhiều → cần ưu tiên nhập sớm.")
    print("- Sau khi giới hạn nhập tối đa, chi phí được kiểm soát tốt hơn.")