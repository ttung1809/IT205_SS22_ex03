from utils.validator import input_empty_string,is_duplicate_id,input_number_check,input_datetime_check,input_minute_flight
from utils.logger import logging

def add_new_flights(flights):
    while True:
        new_id = input_empty_string("Nhập mã chuyến bay: ")
        if is_duplicate_id(new_id,flights):
            print(f"{new_id} đã tồn tại trên hệ thống!")
            logging.error(f"USER TRY TO IMPORT DUPPLICATE ID IN SYSTEM: {new_id}")
            continue
        break
    new_passengers = input_number_check("Nhập số lượng hành khách: ")
    flight_time = input_datetime_check("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")
    flight_minute = input_minute_flight("Nhập số phút bay: ")

    new_flight = {
        'flight_id': new_id,
        'passengers': new_passengers,
        'depart_time': flight_time,
        'duration_min': flight_minute
    }

    flights.append(new_flight)
    print(f"Thêm chuyến bay {new_id} thành công!")
    logging.info(f"USER ADD SUCCESS NEW ITEM ID: {new_id}")