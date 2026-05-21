# Công ty Rikkei Education quản lý doanh thu theo từng chi nhánh trong 3 tháng gần nhất.

# Mỗi chi nhánh cần nhập doanh thu của từng tháng để phục vụ việc:

# Theo dõi hiệu quả kinh doanh của từng chi nhánh
# So sánh doanh thu giữa các tháng
# Lập báo cáo gửi ban giám đốc
# Phát hiện chi nhánh có doanh thu tăng hoặc giảm bất thường
# Chương trình cho phép nhập và hiển thị doanh thu trực tiếp bằng vòng lặp lồng nhau.

branch_count = int( input("Nhập số lượng chi nhánh: "))
month_count = 3

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
        input(f"Nhập doanh thu Chi nhanh {branch}, thang {month}: "))

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        print(f"Chi nhánh {branch}, thắng {month}: "f"{revenue} triệu đồng")

# Lỗi bài yêu cầu nhập chi nhánh và số tiền của 3 tahngs trong mỗi chi nhánh nhưng code này để sai 
#  do đặt vị trí month_coutn và branch_count không hợp lệ dẫn tới code chạy nhưng sai logic 

branch_count = int( input("Nhập số lượng chi nhánh: "))
month_count = 3

for month in range(1, branch_count + 1):
    for branch in range(1, month_count + 1):
        revenue = int(
        input(f"Nhập doanh thu Chi nhanh {branch}, thang {month}: "))

for month in range(1, branch_count + 1):
    for branch in range(1, month_count + 1):
        print(f"Chi nhánh {branch}, thắng {month}: "f"{revenue} triệu đồng")
   

