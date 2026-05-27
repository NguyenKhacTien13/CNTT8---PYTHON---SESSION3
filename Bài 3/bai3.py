for i in range(3):
    print(f"\n--- Nhân viên thứ {i + 1} ---")

    working_days = int(input("Nhập số ngày công: "))

    if working_days == 0:
        print("Nhân viên nghỉ không lương!")
        continue

    bonus = working_days * 100000

    print("Thưởng Tết:", bonus)
    print("Đã gửi email thông báo thưởng.")