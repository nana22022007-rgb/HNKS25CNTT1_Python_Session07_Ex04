"""
1) Phân tích và thiết kế giải pháp
    Input
        Người dùng nhập số lượng phiếu đăng ký.
        Mỗi phiếu là một chuỗi gồm:
        Họ tên | Khóa học | Mã học viên | Email
    Output
        In thông tin đã chuẩn hóa:
        Họ tên viết hoa đầu từ
        Khóa học chuẩn hóa
        Mã học viên viết hoa
        Email viết thường
        Mã xác nhận
    Hoặc in thông báo lỗi nếu dữ liệu sai.

    Giải pháp
        Dùng split("|") để tách dữ liệu.
        Dùng strip() để xóa khoảng trắng dư.
        Dùng:
        title() cho họ tên và khóa học
        upper() cho mã học viên
        lower() cho email
    Kiểm tra:
        đủ 4 phần dữ liệu
        email có chứa @
        mã học viên dài ít nhất 5 ký tự
    Tạo mã xác nhận bằng:
        RK-001_PYTHON-BASIC
    Thuật toán
        Nhập số lượng phiếu.
        Nếu số lượng <= 0 → báo lỗi và kết thúc.
        Lặp theo số lượng phiếu:
        Nhập dữ liệu
        Tách dữ liệu
        Kiểm tra hợp lệ
        Chuẩn hóa dữ liệu
        In kết quả
        Nếu dữ liệu sai → bỏ qua phiếu đó.
"""

quantity_sub = int(input('Nhập số lượng phiếu cần đăng ký: '))

if quantity_sub <= 0:
    print('Số lượng phiếu đăng ký không hợp lệ')
else:
    for i in range(1, quantity_sub + 1):
        print(f'Học viên thứ {i}')

        raw_input = input(
            'Nhập thông tin theo thứ tự: Họ tên học viên | Tên khóa học | Mã học viên | Email: '
        )

        student_inf = raw_input.split("|")

        if len(student_inf) != 4:
            print('Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này')
            continue

        student_name = student_inf[0].strip().title()
        student_course = student_inf[1].strip().title()
        student_id = student_inf[2].strip().upper()
        student_email = student_inf[3].strip().lower()

        if '@' not in student_email:
            print('Email không hợp lệ. Bỏ qua phiếu này')
            continue

        if len(student_id) < 5:
            print('Mã học viên không hợp lệ. Bỏ qua phiếu này')
            continue

        confirm_code = student_id + "_" + student_course.upper().replace(" ", "-")

        print('===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====')
        print(f'Học viên: {student_name}')
        print(f'Khóa học: {student_course}')
        print(f'Mã học viên: {student_id}')
        print(f'Email: {student_email}')
        print(f'Mã xác nhận: {confirm_code}')