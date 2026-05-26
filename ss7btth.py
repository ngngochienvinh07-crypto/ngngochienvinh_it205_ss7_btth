raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    choice = int(input('''
        ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
        1. Hiển thị chuỗi dữ liệu gốc
        2. Chuẩn hóa Họ tên và tính tuổi
        3. Tạo Mã ID và Email tự động
        4. Thoát chương trình
        =====================================
        Nhập lựa chọn của bạn (1-4): '''))

    match choice:
        case 1:
            print(f'Chuỗi dữ liệu gốc hiện tại: \n{raw_input}')

        case 2:
            input_list = raw_input.split(';')
            full_name = input_list[0]
            full_name = full_name.strip()
            full_name = full_name.title()
            birth_year = input_list[1]
            age = 2026 - int(birth_year)
            print(f'''
                [KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:
                - Họ và tên: {full_name}
                - Tuổi hiện tại: {age} tuổi''')
            
        case 3:
             full_name, birth_year = raw_input.split(";")
             full_name = full_name.strip().title()
             birth_year = birth_year.strip()
             first_name, middle_name, last_name = full_name.split()
             email = f"{first_name[0]}{middle_name[0]}{last_name}@company.com".lower()

             member_id = last_name.upper() + birth_year[-2:]
             
             print('\n====================================')
             print(f"{'THẺ THÀNH VIÊN MỚI':^36}")
             print('====================================')
             print(f"{'Họ và tên':<10} : {full_name}")
             print(f"{'Mã ID':<10} : {member_id}")
             print(f"{'Email':<10} : {email}")
             print('====================================\n')

        case 4:
            print('Thoát chương trình')
            break

        case _:          
            print( 'Thông tin không hợp lệ')