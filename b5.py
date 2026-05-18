# . Bảng thiết kế dữ liệu
# Tên biến     |	  Câu hỏi input	                                | Kiểu dữ liệu
# patient_name |   "Họ và tên bệnh nhân: " 	                        |  String
# patient_age  |   "Tuổi: "	                                        |  Integer
# spo2_level   |   "Nồng độ oxy trong máu - SpO2: "	                |  Float
# heart_rate   |   "Nhịp tim - Nhịp/phút: "	                        |   Integer
# has_insurance|	"Có thẻ Bảo hiểm Y tế không? (yes/no): "	    |   String (yes/no)

# Thiết kế luồng chương trình (Pseudocode)
# Khởi động chương trình
# Thu thập thông tin bệnh nhân
# Gọi hàm collect_patient_info()
# Phân luồng y khoa
# Gọi hàm triage(spo2_level, heart_rate)
# Tính toán viện phí
# Gọi hàm calculate_fee(patient_age, has_insurance)
# In Phiếu Khám Bệnh Điện Tử
# Hiển thị thông tin bệnh nhân, mức độ cảnh báo, viện phí
# In Log hệ thống
# Hiển thị tên biến và kiểu dữ 

# Thiết kế câu hỏi input() thân thiện, có hướng dẫn và ví dụ cụ thể để tránh người dùng nhập sai.
# Họ và tên bệnh nhân: "Họ và tên bệnh nhân: "
# Tuổi: "Tuổi: "
# Nồng độ oxy trong máu - SpO2: "Nồng độ oxy trong máu - SpO2: "
# Nhịp tim - Nhịp/phút: "Nhịp tim - Nhịp/phút: "
# Có thẻ Bảo hiểm Y tế không? "Có thẻ Bảo hiểm Y tế không? (Vui lòng chỉ gõ 'yes' hoặc 'no'): "

# KHỞI TẠO & THU THẬP DỮ LIỆU
print("--- KIOSK Y TẾ TỰ ĐỘNG ---")
full_name = input("Họ tên (Ví dụ: Nguyen Van A): ")
age_str = input("Tuổi (Ví dụ: 25): ")
temp_str = input("Thân nhiệt °C (Ví dụ: 36.5): ")
sys_str = input("Huyết áp tâm thu (Ví dụ: 120): ")
dia_str = input("Huyết áp tâm trương (Ví dụ: 80): ")
# XỬ LÝ ÉP KIỂU
full_name = str(full_name)
age = int(age_str)
body_temperature = float(temp_str)
systolic_bp = int(sys_str)
diastolic_bp = int(dia_str)
# HIỂN THỊ: PHIẾU KHÁM BỆNH

print("   PHIẾU KHÁM BỆNH")
print(f"Họ và tên: {full_name}")
print(f"Tuổi:      {age} tuổi")
print(f"Nhiệt độ:  {body_temperature} °C")
print(f"Huyết áp:  {systolic_bp}/{diastolic_bp} mmHg")
# HIỂN THỊ: 
print("\n[SYSTEM LOG]")
print(f"full_name: {full_name} | {type(full_name)}")
print(f"age: {age} | {type(age)}")
print(f"body_temperature: {body_temperature} | {type(body_temperature)}")
print(f"systolic_bp: {systolic_bp} | {type(systolic_bp)}")
print(f"diastolic_bp: {diastolic_bp} | {type(diastolic_bp)}")
