def clock_in(attendance_book):
    emp_id = input("Nhập mã nhân viên: ")
    for record in attendance_book:
        if record["id"] == emp_id:
            print(f"Lỗi: Mã nhân viên {emp_id} đã tồn tại.")
            return

    name = input("Nhập tên nhân viên: ")
    time_in = input("Nhập giờ vào (HH:MM): ")
    
    new_record = {
        "id": emp_id,
        "name": name,
        "times": (time_in, None)
    }
    attendance_book.append(new_record)
    print(f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {time_in}!")

def clock_out(attendance_book):
    emp_id = input("Nhập mã nhân viên: ")
    time_out = input("Nhập giờ ra (HH:MM): ")
    
    for record in attendance_book:
        if record["id"] == emp_id:
            time_in = record["times"][0]
            record["times"] = (time_in, time_out)
            print(f"Thành công: Đã ghi nhận {emp_id} chấm công ra lúc {time_out}!")
            return
            
    print("Lỗi: Không tìm thấy nhân viên.")
