from datetime import datetime

def evaluate_flex_time(attendance_book):
    print("--- ĐÁNH GIÁ VI PHẠM ---")
    time_format = "%H:%M"
    limit_time = datetime.strptime("10:00", time_format)
    
    for record in attendance_book:
        emp_id = record["id"]
        time_in_str, time_out_str = record["times"]
        
        if time_in_str and time_out_str:
            time_in = datetime.strptime(time_in_str, time_format)
            time_out = datetime.strptime(time_out_str, time_format)
            
            if time_in > limit_time:
                print(f"{emp_id} - Vi phạm: Đến muộn quá 90 phút.")
            else:
                duration = (time_out - time_in).total_seconds() / 3600
                if duration < 9:
                    print(f"{emp_id} - Vi phạm: Về sớm, chưa hoàn thành đủ 9 tiếng bù giờ.")
                else:
                    print(f"{emp_id} - Hợp lệ: Hoàn thành ca làm việc.")
