for i in range(3):
    print(f"\n===== Nhân viên thứ {i + 1} =====")

    employee_id = input("Nhập mã nhân viên: ").strip()
    full_name = input("Nhập họ và tên: ").strip()
    department = input("Nhập phòng ban: ").strip()

    if employee_id == "" or full_name == "":
        print("Lỗi: Mã nhân viên và Họ tên không được để trống!")
        continue

    print("\n===== HỒ SƠ NHÂN SỰ =====")
    print("Mã nhân viên:", employee_id)
    print("Họ và tên:", full_name)
    print("Phòng ban:", department)

print("\nHoàn thành nhập hồ sơ nhân sự.")