import datetime
def calculate_eta(flight_list):
    print("----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----")
    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()
    for flight in flight_list:
        if flight["flight_id"] == flight_id:
            depart = datetime.datetime.strptime(flight["depart_time"], "%Y-%m-%d %H:%M:%S")
            eta = depart + datetime.timedelta(minutes=flight["duration_min"])
            print(f"-> Chuyến bay {flight_id} cất cánh lúc: {flight['depart_time']}")
            print(f"-> Thời gian hạ cánh dự kiến (ETA): {eta}")
            return
    print(">> Không tìm thấy chuyến bay với mã này.")
