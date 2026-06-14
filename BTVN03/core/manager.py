from datetime import datetime

def check_duplicate_id(flight_id, flight_list):
    flight_id = flight_id.strip().upper()

    for flight in flight_list:

        if flight["flight_id"] == flight_id:
            return True
    return False


def add_flight(flights):
    print("----- TIẾP NHẬN CHUYẾN BAY MỚI -----")

    flight_id = input("Nhập mã chuyến bay: ").strip().upper()

    if check_duplicate_id(flight_id, flights):
        print("Mã chuyến bay đã tồn tại!")
        return

    try:
        passengers = int(input("Nhập số lượng hành khách: "))

        depart = input("Nhập thời gian cất cánh (YYYY-MM-DD HH:MM:SS): ")

        datetime.strptime(depart, "%Y-%m-%d %H:%M:%S")

        duration = int(input("Nhập số phút bay: "))

        flights.append({"flight_id": flight_id, "passengers": passengers, "depart_time": depart, "duration_min": duration})

        print(f">> Thêm chuyến bay {flight_id} thành công!")
    except ValueError:
        print("Sai định dạng thời gian! Vui lòng nhập đúng chuẩn YYYY-MM-DD HH:MM:SS")