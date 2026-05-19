# triển khai code
# Khởi tạo giá trị ban đầu không hợp lệ
number_of_employees = 0

# Vòng lặp kiểm tra dữ liệu hợp lệ
while number_of_employees <= 0:

    # Nhập số lượng nhân sự mới
    number_of_employees = int(
        input("Vui lòng nhập số lượng nhân sự mới trong tháng này: ")
    )

    # Kiểm tra dữ liệu không hợp lệ
    if number_of_employees <= 0:
        print(" Lỗi: Số lượng nhân sự phải lớn hơn 0. Vui lòng nhập lại!")

# Khi nhập đúng
print(" Ghi nhận thành công!")
print("Số lượng nhân sự mới:", number_of_employees)