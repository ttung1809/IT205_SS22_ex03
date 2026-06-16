import math
from datetime import datetime
def show_flights(flights):
    if len(flights) == 0:
        print("Danh sách chuyến bay rỗng!")
        return 
    
    for item in flights:
        print(f"Mã: {item['flight_id']:<10} | Khởi hành: {item['depart_time'].strftime('%Y-%m-%d %H:%M:%S'):<25} | Số khách: {item['passengers']:<10} | Dự phòng: {math.ceil(item['passengers']/10)} Thùng nước")
