import numpy as np

# 1. Tạo ma trận điểm
scores = np.array([
    [8.0, 7.5, 8.5, 7.0],
    [6.5, 6.0, 7.0, 6.5],
    [9.0, 8.5, 9.0, 8.5],
    [5.0, 5.5, 6.0, 5.5],
    [7.5, 7.0, 8.0, 7.5],
    [4.5, 5.0, 5.5, 5.0],
    [8.5, 9.0, 8.0, 9.0],
    [6.0, 6.5, 6.0, 6.5],
    [7.0, 7.5, 7.0, 8.0],
    [9.5, 9.0, 9.5, 9.0]
])

print("Shape:", scores.shape)
print("Số chiều (ndim):", scores.ndim)
print("Kiểu dữ liệu (dtype):", scores.dtype)

# 2. Tính điểm tổng kết
weights = np.array([0.1, 0.2, 0.3, 0.4])
final_score = scores @ weights
print("\nĐiểm tổng kết:", final_score)

# 3. Xếp loại A, B, C, D
def classify(score):
    if score >= 8:
        return 'A'
    elif score >= 6.5:
        return 'B'
    elif score >= 5:
        return 'C'
    else:
        return 'D'

rank = [classify(s) for s in final_score]
print("\nXếp loại:", rank)

# 4. SV cao nhất và thấp nhất
max_idx = np.argmax(final_score)
min_idx = np.argmin(final_score)
print("\nSV điểm cao nhất:", max_idx, "->", final_score[max_idx])
print("SV điểm thấp nhất:", min_idx, "->", final_score[min_idx])

# 5. Lọc SV >= 7.0
passed = np.where(final_score >= 7.0)[0]
print("\nSV >= 7.0:", passed)

# 6. SV có ít nhất 1 điểm < 5
low_component = np.where(np.any(scores < 5.0, axis=1))[0]
print("\nSV có điểm thành phần < 5:", low_component)

# 7. Sắp xếp giảm dần và top 3
rank_idx = np.argsort(final_score)[::-1]
top3 = rank_idx[:3]
print("\nTop 3 SV:", top3)

# 8. Chuẩn hóa Z-score điểm cuối kỳ
final_exam = scores[:, 3]
z_scores = (final_exam - final_exam.mean()) / final_exam.std()
print("\nZ-score điểm cuối kỳ:", z_scores)

# Nhận xét
print("\nNhận xét:")
print("- Z-score > 0: điểm trên trung bình")
print("- Z-score < 0: điểm dưới trung bình")
print("- Độ phân tán càng lớn → lớp càng phân hóa rõ")