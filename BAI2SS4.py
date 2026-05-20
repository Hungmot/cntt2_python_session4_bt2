total_revenue = 0
high_days = 0

for i in range(1, 8):
    revenue = int(input("Nhập doanh thu ngày " + str(i) + ": "))
    total_revenue += revenue
    if revenue >= 5000000:
        high_days += 1

average_revenue = total_revenue / 7

print("Tổng doanh thu tuần:", total_revenue, "VND")
print("Doanh thu trung bình mỗi ngày:", int(average_revenue), "VND")
print("Số ngày đạt doanh thu cao:", high_days)
