from core.logistics import show_flights
from core.manager import add_new_flights
from utils.time_helper import calculate_time
from datetime import datetime
from utils.file_helper import create_log_folder
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": datetime.strptime("2026-06-15 08:00:00",'%Y-%m-%d %H:%M:%S'), "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": datetime.strptime("2026-06-15 13:30:00",'%Y-%m-%d %H:%M:%S'), "duration_min": 45}   # Hà Nội - Vinh
]

def main():
    while True:
        print( "HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION".center(50,"=") )
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("="*50)
        try:
            choice = int(input("Mời nhập lựa chọn: "))
        except ValueError:
            print("Giá trị không hợp lệ!")
            continue
        match(choice):
            case 1:
                show_flights(flights)
            case 2:
                add_new_flights(flights)
            case 3:
                calculate_time(flights)
            case 4:
                create_log_folder()
            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
if __name__ == "__main__":
    main()