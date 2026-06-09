blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A+-350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def display_inventory():
    global blood_inventory

    print("--- DANH SÁCH KHO MÁU ---")

    if len(blood_inventory) == 0:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print(f"{'Mã Túi':<8} | {'Người Hiến':<20} | {'Nhóm Máu':<8} | {'Thể Tích':<10} | {'Ngày Hết Hạn'}")
    print("-" * 75)

    total_volume = 0

    for item in blood_inventory:
        value = item.rsplit("-", 4)

        bag_id = value[0]
        donor = value[1]
        blood_type = value[2]
        volume = int(value[3])
        expiry = value[4]

        total_volume += volume

        print(
            f"{bag_id:<8} | "
            f"{donor:<20} | "
            f"{blood_type:<8} | "
            f"{str(volume) + ' ml':<10} | "
            f"{expiry}"
        )

    print("-" * 75)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag():
    global blood_inventory

    print("--- NHẬP TÚI MÁU MỚI ---")

    while True:
        bag_id = input("Nhập mã túi máu mới: ").strip().upper()

        if len(bag_id) == 0:
            print("Lỗi: Mã túi máu không được để trống!")
            return

        exist = False

        for item in blood_inventory:
            value = item.rsplit("-", 4)

            if value[0] == bag_id:
                exist = True
                break

        if exist:
            print(f"Lỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

        break

    while True:
        donor = input("Nhập tên người hiến: ").strip().title()

        if len(donor) == 0:
            print("Lỗi: Tên người hiến không được để trống!")
            return

        break

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    while True:
        volume = input("Nhập thể tích (ml): ").strip()

        if not volume.isdigit() or int(volume) <= 0:
            print("Lỗi: Thể tích phải là số nguyên lớn hơn 0!")
            return

        break

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([bag_id, donor, blood_type, volume, expiry])

    blood_inventory.append(new_bag)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print("Dữ liệu lưu:")
    print(new_bag)


def update_expiry():
    global blood_inventory

    print("--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for index, item in enumerate(blood_inventory):
        value = item.rsplit("-", 4)

        if value[0] == bag_id:
            new_expiry = input("Nhập ngày hết hạn mới: ").strip()

            value[4] = new_expiry

            blood_inventory[index] = "-".join(value)

            print(f"Thành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")
            return

    print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def remove_blood_bag():
    global blood_inventory

    print("--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if len(bag_id) == 0:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    for index, item in enumerate(blood_inventory):
        value = item.rsplit("-", 4)

        if value[0] == bag_id:
            blood_inventory.pop(index)

            print(f"Thành công: Đã xuất túi máu {bag_id} khỏi kho!")
            return

    print(f"Lỗi: Không tìm thấy túi máu {bag_id} trong kho!")


while True:
    print("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
""")

    while True:
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice.isdigit() and 1 <= int(choice) <= 5:
            choice = int(choice)
            break

        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

    match choice:
        case 1:
            display_inventory()

        case 2:
            add_blood_bag()

        case 3:
            update_expiry()

        case 4:
            remove_blood_bag()

        case 5:
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break