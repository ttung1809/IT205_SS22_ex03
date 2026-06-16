from utils.validator import input_empty_string
from datetime import datetime,timedelta

def calculate_time(flights):
    id = input_empty_string("Nhập mã chuyến bay cần tính: ")
    for item in flights:
        if item['flight_id'].strip().upper() == id.strip().upper():
            print(f"-> Chuyến bay {id} cất cánh lúc: {item['depart_time']}")
            # estimate_time = datetime.strftime('%Y-%m-%d %H:%M:%S')
            # estimate_time += item['duration_min']
            # estimate_time = datetime.strftime('%Y-%m-%d %H:%M:%S')
            estimate_time = item['depart_time'] + timedelta(minutes=item['duration_min'])
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {estimate_time}")
            return
    print(f"Không tìm thấy ID: {id}!")
