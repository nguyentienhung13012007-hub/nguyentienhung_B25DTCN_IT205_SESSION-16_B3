# Phân tích Input/Output của các hàm
# Hàm validate_gender(gender_input) (Helper Function):

# Input: Chuỗi giới tính do người dùng nhập (String).

# Xử lý: Loại bỏ khoảng trắng thừa hai đầu bằng .strip(), chuyển toàn bộ về chữ thường bằng .lower(). Kiểm tra xem chuỗi có bằng "nam" hoặc "nu" hay không.

# Output: Trả về True nếu hợp lệ, ngược lại trả về False (Boolean).

# Hàm find_patient_index(patient_list, patient_id) (Helper Function):

# Input: Danh sách tổng tất cả bệnh nhân (List of Lists) và Mã bệnh nhân cần tìm (String).

# Xử lý: Chuẩn hóa mã bệnh nhân đầu vào (.strip().upper()). Duyệt qua từng phần tử trong danh sách, so sánh với mã bệnh nhân của từng hồ sơ (phần tử tại index 0 của list con).

# Output: Trả về vị trí index (kiểu Integer) của bệnh nhân trong danh sách nếu tìm thấy. Nếu không tìm thấy, trả về -1.

# Hàm nghiệp vụ chính (display_patients, add_patient, update_diagnosis, search_by_disease):

# Input: Đều nhận tham số là danh sách tổng bệnh nhân patient_list.

# Output: Không trả về giá trị (None), xử lý trực tiếp hiển thị hoặc thay đổi dữ liệu dựa trên tham chiếu.

# 2. Cơ chế truyền tham số trong Python (Reference vs Value)
# Khi ta truyền biến patients (kiểu List) vào các hàm, Python thực chất đang truyền tham chiếu (Pass-by-assignment / Reference). Điều này có nghĩa là hàm không tạo ra một bản sao mới của danh sách, mà biến patient_list bên trong hàm sẽ trỏ thẳng vào cùng một vùng nhớ với danh sách patients ở ngoài chương trình chính.

# Hệ quả: Mọi hành động thay đổi cấu trúc danh sách (như .append()) hoặc cập nhật giá trị phần tử bên trong hàm sẽ tác động trực tiếp và làm thay đổi vĩnh viễn dữ liệu của danh sách gốc bên ngoài hàm.



def validate_gender(gender_input):
    """Kiểm tra giới tính nhập vào có hợp lệ hay không (chỉ chấp nhận nam/nu)"""
    cleaned_gender = gender_input.strip().lower()
    if cleaned_gender == "nam" or cleaned_gender == "nu":
        return True
    return False

def find_patient_index(patient_list, patient_id):
    """Tìm kiếm vị trí index của bệnh nhân dựa trên mã BN. Trả về -1 nếu không thấy"""
    cleaned_id = patient_id.strip().upper()
    for i in range(len(patient_list)):
        if patient_list[i][0] == cleaned_id:
            return i
    return -1



def display_patients(patient_list):
    """Chức năng 1: Hiển thị danh sách bệnh nhân đang điều trị"""
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if not patient_list:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    for i, patient in enumerate(patient_list, 1):
        print(f"{i}. Mã: {patient[0]:<5} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")

def add_patient(patient_list):
    """Chức năng 2: Tiếp nhận bệnh nhân mới với các bước chuẩn hóa và chặn lỗi"""
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
 
    p_id = input("Nhập mã bệnh nhân: ").strip()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
    p_id = p_id.upper()

    if find_patient_index(patient_list, p_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    p_name = input("Nhập tên bệnh nhân: ").strip()
    if not p_name:
        print("Tên bệnh nhân không được để trống!")
        return
    p_name = " ".join(p_name.split()).title()

    p_gender = input("Nhập giới tính Nam/Nu: ")
    while not validate_gender(p_gender):
        print("\nGiới tính không hợp lệ, vui lòng nhập lại!")
        p_gender = input("Nhập giới tính Nam/Nu: ")
    p_gender = p_gender.strip().capitalize() # Chuẩn hóa thành 'Nam' hoặc 'Nu'

    p_diagnosis = input("Nhập chẩn đoán bệnh: ").strip()
    if not p_diagnosis:
        print("Chẩn đoán bệnh không được để trống!")
        return
    p_diagnosis = p_diagnosis.capitalize() # Chuẩn hóa viết hoa chữ cái đầu câu

    new_patient = [p_id, p_name, p_gender, p_diagnosis]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    """Chức năng 3: Cập nhật chẩn đoán bệnh theo mã bệnh nhân"""
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    p_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    if not p_id:
        print("Mã bệnh nhân không được để trống!")
        return
        
    index = find_patient_index(patient_list, p_id)
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {p_id.upper()}!")
        return
        
    current_patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {current_patient[1]}")
    print(f"Chẩn đoán hiện tại: {current_patient[3]}")
    
    new_diag = input("Nhập chẩn đoán mới: ").strip()
    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return
        
    current_patient[3] = new_diag.capitalize()
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    """Chức năng 4: Tìm kiếm và thống kê số lượng bệnh nhân theo tên bệnh"""
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    keyword = input("Nhập từ khóa tên bệnh: ").strip()
    if not keyword:
        print("Từ khóa tìm kiếm không được để trống!")
        return
        
    count = 0
    print("Kết quả tìm kiếm:")
    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1
            print(f"{count}. Mã: {patient[0]:<5} | Tên: {patient[1]:<15} | Giới tính: {patient[2]:<4} | Bệnh: {patient[3]}")
            
    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")


def main():
  
    patients = [
        ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
        ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("===========================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()