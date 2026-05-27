total_budget = 0

for i in range(3):
    print(f"\n--- Nhân viên thứ {i + 1} ---")

    salary = int(input("Nhập lương nhân viên: "))

    total_budget += salary

print("\nTổng quỹ lương cần chuẩn bị:", total_budget, "VNĐ")