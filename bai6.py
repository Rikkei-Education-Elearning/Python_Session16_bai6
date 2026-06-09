blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]

def display_inventory(inventory):
    """Chức năng 1: Xem danh sách túi máu và tính tổng thể tích"""
    if not inventory:
        print("\nKho máu hiện chưa có túi máu nào.")
        return
        
    print("\n--- DANH SÁCH KHO MÁU ---")
    print(f"{'Mã Túi':<8} | {'Người Hiến':<17} | {'Nhóm Máu':<8} | {'Thể Tích':<8} | Ngày Hết Hạn")
    print("-" * 62)
    
    total_volume = 0
    for bag in inventory:
        bag_id, name, blood_type, volume, expiry = bag.split("-")
        total_volume += int(volume)
        print(f"{bag_id:<8} | {name:<17} | {blood_type:<8} | {volume:<3} ml   | {expiry}")
        
    print("-" * 62)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")

def add_blood_bag(inventory):
    """Chức năng 2: Nhập túi máu mới kèm chuẩn hóa và kiểm tra lỗi"""
    print("\n--- NHẬP TÚI MÁU MỚI ---")
    
    bag_id = input("Nhập mã túi máu mới: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return
        
    for bag in inventory:
        if bag.split("-")[0] == bag_id:
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    name = input("Nhập tên người hiến: ").strip()
    if not name:
        print("\nLỗi: Tên người hiến không được để trống!")
        return
    name = " ".join(name.split()).title()

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume_input = input("Nhập thể tích (ml): ").strip()
    if not volume_input.isdigit() or int(volume_input) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    new_bag = "-".join([bag_id, name, blood_type, volume_input, expiry])
    inventory.append(new_bag)
    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print("Sau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(new_bag)

def update_expiry(inventory):
    """Chức năng 3: Gia hạn / Sửa ngày hết hạn (Xử lý tính bất biến của String)"""
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")
    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    found_index = -1
    for index, bag in enumerate(inventory):
        if bag.split("-")[0] == bag_id:
            found_index = index
            break

    if found_index == -1:
        print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")
        return

    new_expiry = input("Nhập ngày hết hạn mới: ").strip()
    bag_info = inventory[found_index].split("-")
    bag_info[4] = new_expiry
    
    inventory[found_index] = "-".join(bag_info)
    print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")

def remove_blood_bag(inventory):
    """Chức năng 4: Xuất / Hủy túi máu khỏi kho"""
    print("\n--- XUẤT / HỦY TÚI MÁU ---")
    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()
    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for index, bag in enumerate(inventory):
        if bag.split("-")[0] == bag_id:
            inventory.pop(index)
            print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")

def main():
    """Hàm main điều hướng Menu hệ thống"""
    while True:
        print("\n=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===")
        print("1. Xem danh sách túi máu trong kho")
        print("2. Nhập túi máu mới")
        print("3. Gia hạn / Sửa ngày hết hạn")
        print("4. Xuất / Hủy túi máu")
        print("5. Thoát chương trình")
        print("========================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("\nCảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    main()