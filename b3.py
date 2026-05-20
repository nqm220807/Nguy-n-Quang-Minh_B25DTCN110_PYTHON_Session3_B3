print("Nhập dữ liệu nhân sự")

for i in range(1, 4) :
    print (f"--nhân viên thứ {i}")
    employee_code = input("Nhập mã nhân viên: ")
    employee_name = input ("Nhập họ và tên: ")
    Working_epartment = input("Nhập phòng ban: ")
# xoá hai khaongr trắng ở đầu
    employee_code = employee_code.strip()
    employee_name = employee_name.strip()
    Working_epartment = Working_epartment.strip() 
# ktra xem có bị bỏ trống 
    if employee_code =="" or employee_name =="" or Working_epartment =="" :
        print ("[CANH BAO] Dữ Liệu tên hoặc mã khong hợp Lệ! Huy bo tao hồ so cho nhân viên nay.")
        continue
    
    print ("++++++ Hồ sơ nhân sự ++++++")
    print (f"Mã nhân viên   :{employee_code}")
    print (f"Tên nhân viên   :{employee_name}")
    print (f"Phòng ban   :{Working_epartment}")

print("Kết Thúc ")