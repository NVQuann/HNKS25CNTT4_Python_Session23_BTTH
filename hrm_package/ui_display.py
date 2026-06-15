from tabulate import tabulate

def display_records(attendance_book):
    headers = ["Mã NV", "Tên Nhân Viên", "Giờ Vào", "Giờ Ra"]
    table_data = []
    for record in attendance_book:
        time_in, time_out = record["times"]
        time_out_display = time_out if time_out is not None else "[Đang làm việc]"
        table_data.append([record["id"], record["name"], time_in, time_out_display])
    
    print("--- BẢNG CHẤM CÔNG ---")
    print(f"{'Mã NV':<6}| {'Tên Nhân Viên':<21}| {'Giờ Vào':<8}| {'Giờ Ra'}")
    print("-" * 50)
    for record in table_data:
        print(f"{record[0]:<6}| {record[1]:<21}| {record[2]:<8}| {record[3]}")
    print("-" * 50)