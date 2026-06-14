from logistics import show_schedule_and_logistics
from manager import add_new_flight
from time_helper import calculate_eta
from file_helper import create_log_folder
flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120},
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}
]
def main_menu():
    while True:
        print("===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
        except ValueError:
            print(">> Lỗi: Vui lòng nhập số từ 1-5.")
            continue
        match choice:
            case 1:
                show_schedule_and_logistics(flights)
            case 2:
                add_new_flight(flights)
            case 3:
                calculate_eta(flights)
            case 4:
                create_log_folder()
            case 5:
                print("Cảm ơn kỹ sư đã sử dụng hệ thống!")
                break
            case _:
                print(">> Lỗi: Vui lòng nhập số từ 1-5.")
if __name__ == "__main__":
    main_menu()
