from datetime import (datetime, timedelta)

def calculate_eta(flights):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")

    code = input("Nhập mã chuyến bay cần tính: ").strip().upper()

    for flight in flights:
        if flight["flight_id"] == code:
            depart = datetime.strptime(flight["depart_time"], "%Y-%m-%d %H:%M:%S")

            eta = depart + timedelta(minutes=flight["duration_min"])

            print(f"-> Chuyến bay {code} cất cánh lúc: {flight['depart_time']}")

            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta}")

            return

    print("Không tìm thấy chuyến bay")