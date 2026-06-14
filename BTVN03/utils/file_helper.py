import os

def create_log_folder():
    folder = "aviation_logs"

    print("----- KHỞI TẠO THƯ MỤC HỆ THỐNG -----")

    if not os.path.exists(folder):
        print("[SYSTEM] Thư mục chưa tồn tại")

        os.mkdir(folder)

        print("[SYSTEM] Tạo thư mục thành công!")
    else:
        print("Thư mục đã tồn tại, bỏ qua bước khởi tạo")