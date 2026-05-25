raw_data="eMP-001 ;nguyen van a ;0987654321 ; sale | Emp ; Trần Thị B ; 0912-315-678 ; mkt | EMP-003; le van C ; 0988abc123 ; IT "

while True:
    print("=== HỆ THỐNG QUẢN LÝ NHÂN SỰ ===")
    print("1.Hiện thị chuỗi dữ liệu gốc")
    print("2.Chuân hoá dữ liệu và in báo cáo")
    print("3.Tìm kiếm nhân viên theo mã ID")
    print("4 Thoát chương trình")

    choice = int(input("Nhập lựa chọn của bạn: "))
    if choice == 1:
        print(raw_data)
    elif choice == 2:
        print(f"{'ID':<10}|{'NAME':<20}|{'departments':<15}|{'SĐT':<15}")
        print("-" * 65)
    
        employees =raw_data.split("|;")
        for emp in employees:
            value=emp.split(";")

            emp_id =value[0].strip().upper()
            emp_name=value[1].strip().title()
            emp_departments=value[3].strip().upper()

            emp_phone=value[2].strip()
            emp_phone_dash = emp_phone.replace("-", "")

            if emp_phone_dash.isdigit():
                hidden_phone="******"+emp_phone_dash[6:]
            else:
                hidden_phone = "Invalid Format"
            
            print(f"{emp_id:<10}|{emp_name:<20}|{emp_departments:<15}|{hidden_phone:<15}")

    elif choice == 3:
        seard_id=input("nhập id nhân viên cần tìm").strip().upper()

        employees =raw_data.split("|")
        found=False
        for emp in employees:
            value=emp.split(";")

            emp_id =value[0].strip().upper()
            emp_name=value[1].strip().title()
            emp_departments=value[3].strip().upper()

            emp_phone=value[2].strip()
            emp_phone_dash = emp_phone.replace("-", "")

            if emp_phone_dash.isdigit():
                hidden_phone="******"+emp_phone_dash[6:]
            else:
                hidden_phone = "Invalid Format"
            if emp_id == seard_id:
                print(f"ID : {emp_id}")
                print(f"Name : {emp_name}")
                print(f"Departments : {emp_departments}")
                print(f"Phone : {hidden_phone}")

                found=True
                break
        if not found:
            print(" không tìm thấy nhân viên")

    elif choice == 4:
        print("Thoát chương trình")
        break
            
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
'''
(1) Phân tích và thiết kế giải pháp:
Phân tích Input/Output:emp_id,emp_name,emp_departments,hidden_phone(int)
Đề xuất giải pháp: 
Cắt chuỗi thành từng nhân viên 
Cắt nhân viên thành từng thông tin cho vô vòng lặp
gắn các định dang thông tin 
in dữ liệu
'''
