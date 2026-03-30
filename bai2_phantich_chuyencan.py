import numpy as np

# Ma trận chuyên cần (1: có mặt, 0: vắng)
attendance = np.array([
    [1,1,1,1,1,1,1,1,1,1],
    [1,1,0,1,1,0,1,1,1,1],
    [1,0,0,1,1,1,1,0,1,1],
    [1,1,1,1,0,1,1,1,1,1],
    [0,1,1,0,1,1,1,1,0,1],
    [1,1,1,1,1,1,1,1,1,0],
    [1,0,1,0,1,0,1,0,1,0],
    [1,1,1,1,1,1,1,1,0,1],
    [0,0,1,1,1,0,1,1,1,1],
    [1,1,1,0,1,1,1,1,1,1]
])

# 1. Số buổi đi học của mỗi SV
present_count = attendance.sum(axis=1)

# 2. Tỷ lệ chuyên cần (%)
rate = present_count / attendance.shape[1] * 100

# 3. SV bị cảnh báo (< 75%)
warning_idx = np.where(rate < 75)[0]

# 4. Số SV vắng theo từng buổi
absent_count_by_session = (attendance == 0).sum(axis=0)

# 5. Buổi vắng nhiều nhất
worst_session = np.argmax(absent_count_by_session)

# 6. SV đi học đầy đủ
full_attendance = np.where(np.all(attendance == 1, axis=1))[0]

# 7. SV nghỉ 2 buổi liên tiếp
two_absent_in_row = np.where(
    np.any((attendance[:, :-1] == 0) & (attendance[:, 1:] == 0), axis=1)
)[0]

# ===== In kết quả =====
print("Số buổi đi học:", present_count)
print("Tỷ lệ chuyên cần (%):", rate)

print("\nSV bị cảnh báo (<75%):", warning_idx)
print("Số SV vắng theo buổi:", absent_count_by_session)
print("Buổi vắng nhiều nhất:", worst_session)

print("\nSV đi học đầy đủ:", full_attendance)
print("SV nghỉ 2 buổi liên tiếp:", two_absent_in_row)

# ===== 7. Nhận xét =====
print("\nNhận xét:")
if len(warning_idx) == 0:
    print("- Lớp có ý thức học tập tốt, không có sinh viên bị cảnh báo.")
else:
    print(f"- Có {len(warning_idx)} sinh viên cần chú ý về chuyên cần.")

print("- Một số buổi có nhiều sinh viên vắng → cần xem lại lịch học hoặc nội dung buổi học.")
print("- Có sinh viên nghỉ liên tiếp → dấu hiệu thiếu nghiêm túc.")
print("- Nhìn chung, lớp có mức độ chuyên cần khá ổn nếu tỷ lệ trung bình cao.")