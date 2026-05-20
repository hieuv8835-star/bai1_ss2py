heart_rate = 135

# Phân loại mức độ ưu tiên bệnh nhân

if heart_rate > 120:
    print("RED - Nguy kịch, cấp cứu ngay")

elif heart_rate > 100:
    print("YELLOW - Bất thường, cần theo dõi sát")

elif heart_rate < 60:
    print("BLUE - Nhịp tim chậm, cần kiểm tra thêm")

else:
    print("GREEN - Ổn định")