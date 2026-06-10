# Hàm phụ trợ: find_patient_index

# Input (Tham số): records (List các chuỗi hồ sơ), patient_id (String - mã bệnh nhân cần tìm).

# Output (Trả về): Integer (vị trí index của hồ sơ trong list). Trả về -1 nếu không tìm thấy.

# Mô tả luồng xử lý: Duyệt qua từng chuỗi trong records. Dùng .split("-")[0] để lấy mã bệnh nhân ra so sánh với patient_id (đã được chuyển thành chữ hoa). Nếu khớp, trả về vị trí index. Nếu duyệt hết không thấy, trả về -1.

# 2. Hàm chức năng 1: display_records

# Input: records (List).

# Output: None (Chỉ in ra màn hình).

# Mô tả luồng xử lý: Kiểm tra nếu danh sách rỗng thì thông báo. Nếu có dữ liệu, dùng vòng lặp duyệt qua records, tách chuỗi bằng .split("-") và in ra theo định dạng bảng yêu cầu bằng f-string.

# 3. Hàm chức năng 2: add_patient

# Input: records (List).

# Output: None (Cập nhật trực tiếp vào List).

# Mô tả luồng xử lý: * Nhập mã BN, chuẩn hóa (xóa khoảng trắng, viết hoa). Kiểm tra trùng lặp bằng find_patient_index.

# Nhập tên BN, thay thế dấu - bằng khoảng trắng, viết hoa chữ cái đầu .title().

# Nhập năm sinh, kiểm tra .isdigit() và nằm trong khoảng 1900 đến năm hiện tại.

# Nhập chẩn đoán, thay thế dấu - bằng khoảng trắng, viết hoa chữ cái đầu .capitalize().

# Ghép 4 thông tin bằng dấu - và .append() vào records.

# 4. Hàm chức năng 3: update_diagnosis

# Input: records (List).

# Output: None.

# Mô tả luồng xử lý: Nhập mã BN cần sửa. Gọi find_patient_index để tìm. Nếu không thấy, báo lỗi. Nếu thấy: tách chuỗi hồ sơ hiện tại thành List các thành phần bằng .split("-"). Nhập chẩn đoán mới (xóa dấu - và chuẩn hóa). Gán chẩn đoán mới vào phần tử cuối cùng của List vừa tách. Dùng "-".join() để ghép lại thành chuỗi và gán đè vào vị trí index trong records.

# 5. Hàm chức năng 4: generate_age_report

# Input: records (List).

# Output: None.

# Mô tả luồng xử lý: Khởi tạo 3 biến đếm (trẻ em, trưởng thành, người cao tuổi) bằng 0. Duyệt qua records, tách chuỗi lấy năm sinh ở vị trí index 2. Tính tuổi = năm hiện tại - năm sinh. Dùng if/elif/else để tăng biến đếm tương ứng. In kết quả.
import datetime

# ==========================================
# CÁC HÀM PHỤ TRỢ (HELPER FUNCTIONS)
# ==========================================

def find_patient_index(records, patient_id):
    """Tìm vị trí index của hồ sơ theo mã bệnh nhân."""
    target_id = patient_id.strip().upper()
    for index, record in enumerate(records):
        # Tách chuỗi lấy phần tử đầu tiên (Mã BN) để so sánh
        current_id = record.split("-")[0]
        if current_id == target_id:
            return index
    return -1

# ==========================================
# CÁC HÀM NGHIỆP VỤ CHÍNH
# ==========================================

def display_records(records):
    """1. Xem danh sách hồ sơ bệnh án."""
    if not records:
        print("\nHệ thống hiện chưa có hồ sơ nào.")
        return
        
    print("\n--- DANH SÁCH BỆNH NHÂN " + "-" * 50)
    for i, record in enumerate(records, 1):
        # Tách chuỗi "BN001-Nguyen Van A-1985-Viem Phoi" thành List
        data = record.split("-")
        p_id, p_name, p_year, p_diagnosis = data[0], data[1], data[2], data[3]
        
        # Căn lề tên bệnh nhân (ví dụ: <20 là căn trái 20 ký tự)
        print(f"{i}. [{p_id}] {p_name:<20} | Năm sinh: {p_year} | Chẩn đoán: {p_diagnosis}")
    print("-" * 74)

def add_patient(records):
    """2. Thêm hồ sơ bệnh nhân mới."""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    # Xử lý Mã BN
    while True:
        p_id = input("Nhập mã bệnh nhân: ").strip().upper()
        if not p_id:
            continue
        if find_patient_index(records, p_id) != -1:
            print("\nMã bệnh nhân đã tồn tại!")
            return # Yêu cầu báo lỗi và thoát chức năng, hoặc có thể dùng continue để nhập lại
        break
        
    # Xử lý Tên BN (Thay thế '-' thành ' ', sau đó title())
    p_name = input("Nhập tên bệnh nhân: ").strip().replace("-", " ").title()
    
    # Xử lý Năm sinh
    current_year = datetime.datetime.now().year
    while True:
        p_year = input("Nhập năm sinh: ").strip()
        if p_year.isdigit() and 1900 <= int(p_year) <= current_year:
            break
        print("\nNăm sinh không hợp lệ, vui lòng nhập lại!")
        
    # Xử lý Chẩn đoán (Thay thế '-' thành ' ', sau đó capitalize())
    p_diagnosis = input("Nhập chẩn đoán: ").strip().replace("-", " ").capitalize()
    
    # Ghép chuỗi và thêm vào danh sách
    new_record = f"{p_id}-{p_name}-{p_year}-{p_diagnosis}"
    records.append(new_record)
    
    print("\nThêm hồ sơ bệnh nhân thành công!")
    print(f"Dữ liệu được lưu là:\n{new_record}")

def update_diagnosis(records):
    """3. Cập nhật chẩn đoán theo Mã BN."""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()
    
    index = find_patient_index(records, p_id)
    if index == -1:
        print(f"\nKhông tìm thấy bệnh nhân mang mã {p_id}!")
        return
        
    # Lấy hồ sơ hiện tại và tách thành List
    current_record_list = records[index].split("-")
    
    print(f"\nTìm thấy bệnh nhân: {current_record_list[1]}")
    print(f"Chẩn đoán hiện tại: {current_record_list[3]}")
    
    # Nhập chẩn đoán mới
    new_diagnosis = input("Nhập chẩn đoán mới: ").strip().replace("-", " ").capitalize()
    
    # Cập nhật phần tử cuối cùng trong list đã tách
    current_record_list[3] = new_diagnosis
    
    # Ghép lại thành chuỗi và gán đè vào List gốc
    updated_record = "-".join(current_record_list)
    records[index] = updated_record
    
    print("\nCập nhật chẩn đoán thành công!")
    print(f"Dữ liệu mới được lưu:\n{updated_record}")

def generate_age_report(records):
    """4. Báo cáo phân loại theo độ tuổi."""
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    current_year = datetime.datetime.now().year
    
    children = 0
    adults = 0
    seniors = 0
    
    for record in records:
        data = record.split("-")
        birth_year = int(data[2])
        age = current_year - birth_year
        
        if age < 16:
            children += 1
        elif 16 <= age <= 60:
            adults += 1
        else:
            seniors += 1
            
    print(f"Trẻ em: {children} bệnh nhân")
    print(f"Trưởng thành: {adults} bệnh nhân")
    print(f"Người cao tuổi: {seniors} bệnh nhân")
    print("-" * 38)

# ==========================================
# LUỒNG CHẠY CHÍNH CỦA CHƯƠNG TRÌNH (MAIN FLOW)
# ==========================================

def main():
    # Dữ liệu ban đầu (Mock data)
    patient_records = [
        "BN001-Nguyen Van A-1985-Viem Phoi",
        "BN002-Tran Thi B-1990-Sot Xuat Huyet",
        "BN003-Le Van C-2015-Viem Phe Quan"
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_records(patient_records)
        elif choice == '2':
            add_patient(patient_records)
        elif choice == '3':
            update_diagnosis(patient_records)
        elif choice == '4':
            generate_age_report(patient_records)
        elif choice == '5':
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")

# Kích hoạt chương trình
if __name__ == "__main__":
    main()