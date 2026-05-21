# code đã sửa
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

for branch in range(1, branch_count + 1):
    total_students = 0

    print(f"\nChi nhánh {branch}")
    
    for classroom in range(1, class_count + 1):
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count
        
    print(f"Chi nhánh {branch}: {total_students} học viên")

# lỗi là biến total_students đặt ở ngoài vòng lặp for nên khi chạy chỉ khởi tạo 1 lần chứ không theo số lần lặp trong for 
# sau khi tính tổng sinh viên ở chi nhánh 1 thì kết quả vẫn được lưu nên sẽ tính nhầm số sinh viên của chi nhánh 2