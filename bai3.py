# Dữ liệu đầu vào (Input):

# Họ và tên bệnh nhân: Kiểu dữ liệu chuỗi ký tự (str). Ví dụ: "Nguyễn Văn A".

# Mã bệnh án: Kiểu dữ liệu chuỗi ký tự (str) để giữ nguyên định dạng gồm cả chữ và số. Ví dụ: "BN1024".

# Khoa/Phòng khám chỉ định: Kiểu dữ liệu chuỗi ký tự (str). Ví dụ: "Khoa Nội".

# Định dạng đầu ra mong muốn (Output):

# Một chuỗi kết quả được định dạng hiển thị duy nhất trên một dòng theo quy chuẩn:
# Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]

# Bước 1: Hiển thị tiêu đề hệ thống "--- TIẾP NHẬN BỆNH ÁN ---".
# Bước 2: Nhập chuỗi name_patient từ bàn phím.
# Bước 3: Nhập chuỗi medical_id từ bàn phím.
# Bước 4: Nhập chuỗi department từ bàn phím.
# Bước 5: Tạo chuỗi kết quả kết hợp các biến trên 
# Bước 6: Hiển thị chuỗi kết quả ra màn hình bên trong khung thông báo xác nhận.
full_name = input(" Họ và tên bệnh nhân: ")
id = input('Mã bệnh án: ')
clinic = input('Khoa/ Phòng khám chỉ định: ')
print(' --- PHIẾU KHÁM BỆNH ĐIỆN TỬ --- ')
print("Bệnh nhân: ", full_name , "- Mã bệnh án: ", id,"- Chuyển tới: ", clinic)