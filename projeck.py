parking_lot = []

next_id = 1

while True:

    print("""
========= SMART PARKING SYSTEM =========
1. Check-in xe
2. Báo cáo tồn kho
3. Tìm kiếm xe
4. Check-out xe
5. Thoát
""")

    menu = input("Nhập lựa chọn: ").strip()

    if not menu.isdigit():
        print("ERR-05: [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    menu = int(menu)

    if menu < 1 or menu > 5:
        print("ERR-05: [Lỗi]: Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5!")
        continue

    # CHECK IN
    elif menu == 1:

        while True:

            plate = input("Nhập biển số: ").upper().strip()

            if plate == "":
                print("[Lỗi]: Biển số không được để trống!")
                continue

            duplicate = False

            for vehicle in parking_lot:

                if vehicle["plate"] == plate:
                    duplicate = True

            if duplicate:
                print("ERR-01: [Lỗi]: Xe với biển số này đã tồn tại trong bãi!")
            else:
                break

        while True:

            vehicle_type = input(
                "Nhập loại xe (1: Xe máy, 2: Ô tô): "
            ).strip()

            if not vehicle_type.isdigit():

                print(
                    "ERR-02: [Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!"
                )

                continue

            vehicle_type = int(vehicle_type)

            if vehicle_type != 1 and vehicle_type != 2:

                print(
                    "ERR-02: [Lỗi]: Loại xe không hợp lệ (1: Xe máy, 2: Ô tô)!"
                )

                continue

            break

        while True:

            entry_time = input(
                "Nhập giờ vào (0-24): "
            ).strip()

            if not entry_time.isdigit():
                print("[Lỗi]: Giờ vào không hợp lệ!")
                continue

            entry_time = int(entry_time)

            if entry_time < 0 or entry_time > 24:
                print("[Lỗi]: Giờ vào không hợp lệ!")
                continue

            break

        new_vehicle = {
            "id": next_id,
            "plate": plate,
            "type": vehicle_type,
            "entry_time": entry_time
        }

        parking_lot.append(new_vehicle)

        next_id += 1

        print(f"[Thành công]: Xe {plate} đã được đăng ký vào bãi.")

    # REPORT
    elif menu == 2:

        if len(parking_lot) == 0:

            print("[Thông báo]: Bãi xe hiện đang trống!")

        else:

            print("-" * 60)

            print(
                f"{'ID':<5}"
                f"{'BIỂN SỐ':<20}"
                f"{'LOẠI XE':<15}"
                f"{'GIỜ VÀO':<10}"
            )

            print("-" * 60)

            for vehicle in parking_lot:

                if vehicle["type"] == 1:
                    vehicle_name = "Xe máy"
                else:
                    vehicle_name = "Ô tô"

                print(
                    f"{vehicle['id']:<5}"
                    f"{vehicle['plate']:<20}"
                    f"{vehicle_name:<15}"
                    f"{vehicle['entry_time']:<10}"
                )

    # SEARCH
    elif menu == 3:

        plate = input(
            "Nhập biển số cần tìm: "
        ).upper().strip()

        found = False

        for vehicle in parking_lot:

            if vehicle["plate"] == plate:

                found = True

                print("Thông tin xe tìm thấy:")

                print(vehicle)

                break

        if found == False:

            print(
                f"ERR-04: [Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!"
            )

    # CHECK OUT
    elif menu == 4:

        plate = input(
            "Nhập biển số check-out: "
        ).upper().strip()

        found = False

        for vehicle in parking_lot:

            if vehicle["plate"] == plate:

                found = True

                while True:

                    exit_time = input(
                        "Nhập giờ ra: "
                    ).strip()

                    if not exit_time.isdigit():

                        print("[Lỗi]: Giờ ra phải là số!")

                        continue

                    exit_time = int(exit_time)

                    if exit_time < vehicle["entry_time"]:

                        print(
                            "ERR-03: [Lỗi]: Giờ ra phải sau hoặc bằng giờ vào!"
                        )

                        continue

                    break

                parking_hour = exit_time - vehicle["entry_time"]

                if vehicle["type"] == 1:

                    fee = parking_hour * 5000

                else:

                    fee = parking_hour * 20000

                print("\n===== HÓA ĐƠN =====")

                print("Biển số:", vehicle["plate"])

                print("Giờ vào:", vehicle["entry_time"])

                print("Giờ ra:", exit_time)

                print("Tổng phí:", fee, "VNĐ")

                parking_lot.remove(vehicle)

                print(
                    f"[Thành công]: Xe {plate} đã check-out khỏi bãi."
                )

                break

        if found == False:

            print(
                f"ERR-04: [Lỗi]: Không tìm thấy biển số {plate} trong hệ thống!"
            )

    # EXIT
    elif menu == 5:

        print("Đã thoát chương trình!")

        break