from datetime import datetime
from utils.logger import logging

def is_duplicate_id(id,flights):
    for item in flights:
        if item['flight_id'].strip().upper() == id.strip().upper():
            return True
    return False

def input_empty_string(message):
    while True:
        value = input(message)
        if value != "":
            return value
        
        print("Không được để trống!")

def input_number_check(message):
    while True:
        try:
            passenger_number_input = input(message)
            passenger_number = int(passenger_number_input)
            if passenger_number < 0:
                print("Số lượng không thể < 0!")
                continue
            return passenger_number
        except ValueError:
            print("Giá trị nhập vào không hợp lệ!")
            logging.error(f"User input invalid value: {passenger_number_input}")
            continue
        
def input_datetime_check(message):
    while True:
        try:
            depature_time = input(message)
            
            depature_time = datetime.strptime(
                depature_time,
                "%Y-%m-%d %H:%M:%S"
            )
        
            return depature_time
        
        except ValueError:
            print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")

def input_minute_flight(message):
    while True:
            flight_time_minutes = input_number_check(message)
            if flight_time_minutes < 0 or flight_time_minutes > 60:
                print("Số phút bay không hợp lệ!")
                continue
            return flight_time_minutes