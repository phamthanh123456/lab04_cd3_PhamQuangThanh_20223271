import numpy as np

# 1. Tạo ma trận doanh thu (7 ngày, 5 sản phẩm)
sales = np.array([
    [120, 150, 130, 140, 160],
    [125, 145, 128, 142, 158],
    [130, 155, 135, 150, 162],
    [135, 160, 140, 152, 168],
    [140, 165, 145, 155, 170],
    [138, 162, 142, 153, 169],
    [145, 170, 150, 160, 175]
])

# 2. Tổng doanh thu theo ngày
daily_total = sales.sum(axis=1)
print("Tổng doanh thu từng ngày:", daily_total)

# 3. Tổng và trung bình theo sản phẩm
product_total = sales.sum(axis=0)
product_mean = sales.mean(axis=0)
print("\nTổng doanh thu từng sản phẩm:", product_total)
print("Doanh thu trung bình từng sản phẩm:", product_mean)

# 4. Ngày cao nhất & sản phẩm bán tốt nhất
best_day = np.argmax(daily_total)
best_product = np.argmax(product_total)
print("\nNgày doanh thu cao nhất:", best_day)
print("Sản phẩm bán tốt nhất:", best_product)

# 5. Tăng 8% doanh thu sản phẩm 2 và 5
new_sales = sales.astype(float).copy()
new_sales[:, [1, 4]] *= 1.08
print("\nDoanh thu sau khi tăng:", new_sales)

# 6. So sánh tổng doanh thu trước và sau
before_total = sales.sum()
after_total = new_sales.sum()
print("\nTổng trước:", before_total)
print("Tổng sau:", after_total)

# 7. Ngày có doanh thu > trung bình tuần
high_days = np.where(daily_total > daily_total.mean())[0]
print("\nCác ngày doanh thu cao hơn trung bình:", high_days)

# 8. Sản phẩm ổn định nhất (độ lệch chuẩn nhỏ nhất)
stable_product = np.argmin(sales.std(axis=0))
print("\nSản phẩm ổn định nhất:", stable_product)

# 9. Nhận xét
print("\nNhận xét:")
print("- Sản phẩm", best_product, "có doanh thu cao nhất → nên ưu tiên bán.")
print("- Sản phẩm", stable_product, "ổn định nhất → phù hợp kinh doanh lâu dài.")
print("- Sau khi tăng giá SP 2 và 5, tổng doanh thu tăng lên rõ rệt.")
print("- Các ngày trong high_days là ngày bán tốt → có thể tăng quảng cáo.")