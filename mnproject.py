import logging


def find_device_by_id(devices, device_id):
    """
    Tìm thiết bị theo mã.
    """
    for device in devices:
        if device["id"].lower() == device_id.lower():
            return device
    return None


def input_non_negative_number(message):
    """
    Nhập số >= 0.
    """
    while True:
        try:
            value = float(input(message))

            if value < 0:
                print("Giá trị phải >= 0. Vui lòng nhập lại!")
                continue

            return value

        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập số!")


def show_devices(devices):
    """
    Hiển thị danh sách thiết bị.
    """
    if not devices:
        print("\nHỆ THỐNG HIỆN KHÔNG CÓ THIẾT BỊ NÀO.\n")
        return

    print("\n================ DANH SÁCH THIẾT BỊ ================")

    print(
        f"{'ID':<10}"
        f"{'LOCATION':<25}"
        f"{'OLD INDEX':<15}"
        f"{'NEW INDEX':<15}"
        f"{'STATUS':<15}"
    )

    print("-" * 80)

    for device in devices:
        print(
            f"{device['id']:<10}"
            f"{device['location']:<25}"
            f"{device['old_index']:<15}"
            f"{device['new_index']:<15}"
            f"{device['status']:<15}"
        )

    print()


def update_indices(devices):
    """
    Cập nhật chỉ số điện.
    """
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        logging.error("ERR-E01: Device not found.")
        print("ERR-E01: Không tìm thấy thiết bị.")
        return

    old_index = input_non_negative_number(
        "Nhập chỉ số cũ: "
    )

    while True:
        new_index = input_non_negative_number(
            "Nhập chỉ số mới: "
        )

        if new_index < old_index:
            print(
                "ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ."
            )
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(
        f"Cập nhật chỉ số thành công cho thiết bị {device_id}"
    )

    print("Cập nhật chỉ số thành công!")


def activate_overload(devices):
    """
    Kích hoạt cảnh báo quá tải.
    """
    device_id = input("Nhập mã thiết bị: ").strip()

    device = find_device_by_id(devices, device_id)

    if device is None:
        logging.error("ERR-E01: Device not found.")
        print("ERR-E01: Không tìm thấy thiết bị.")
        return

    if device["status"] == "Overload":
        logging.error(
            "ERR-E04: Device already overload."
        )
        print("ERR-E04: Thiết bị đã ở trạng thái Overload.")
        return

    consumption = (
        device["new_index"]
        - device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            f"Thiết bị {device_id} vượt ngưỡng tiêu thụ ({consumption} kWh)"
        )

        print(
            "Kích hoạt trạng thái Overload thành công!"
        )

    else:
        print(
            f"Thiết bị chưa vượt ngưỡng cảnh báo ({consumption} kWh)."
        )


def calculate_energy_financials(devices):
    """
    Trả về:
    (
        total_consumption,
        discount_rate,
        final_cost
    )
    """

    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"]
            - device["old_index"]
        )

    unit_price = 3000

    base_cost = total_consumption * unit_price

    if total_consumption >= 50000:
        discount_rate = 0.03
    else:
        discount_rate = 0

    final_cost = base_cost * (
        1 - discount_rate
    )

    return (
        total_consumption,
        discount_rate,
        final_cost
    )


def show_financial_report(devices):
    """
    Hiển thị báo cáo tài chính.
    """
    (
        total_consumption,
        discount_rate,
        final_cost
    ) = calculate_energy_financials(devices)

    print("\n========== BÁO CÁO NĂNG LƯỢNG ==========")

    print(
        f"Tổng lượng điện tiêu thụ : "
        f"{total_consumption:,.0f} kWh"
    )

    print(
        f"Chiết khấu áp dụng       : "
        f"{discount_rate * 100:.0f}%"
    )

    print(
        f"Tổng tiền sau giảm giá   : "
        f"{final_cost:,.0f} VND"
    )

    print("=" * 40)


def display_menu():
    print("\n========== SMART ENERGY MONITOR ==========")
    print("1. Xem danh sách thiết bị")
    print("2. Cập nhật chỉ số điện")
    print("3. Kích hoạt cảnh báo quá tải")
    print("4. Tính tổng điện & chi phí")
    print("5. Thoát chương trình")
    print("=" * 43)


def main():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        display_menu()

        try:
            choice = int(
                input("Nhập lựa chọn của bạn: ")
            )

        except ValueError:
            print(
                "Lựa chọn không hợp lệ. Vui lòng nhập số!"
            )
            continue

        if choice == 1:
            show_devices(devices)

        elif choice == 2:
            update_indices(devices)

        elif choice == 3:
            activate_overload(devices)

        elif choice == 4:
            show_financial_report(devices)

        elif choice == 5:
            print(
                "\nCảm ơn bạn đã sử dụng hệ thống!"
            )
            print("Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không tồn tại. Vui lòng nhập lại!"
            )


if __name__ == "__main__":
    main()