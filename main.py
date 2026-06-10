inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):
    if not inventory_list:
        print("\nKho hàng hiện đang trống!")
        return

    print("\n" + "="*45)
    print(f"{'ID':<10}{'Tên hàng hóa':<20}{'Số lượng tồn':<15}")
    print("-"*45)
    for item in inventory_list:
        print(f"{item['id']:<10}{item['name']:<20}{item['quantity']:<15}")
    print("="*45)

def add_item(inventory_list):
    print("\n--- THÊM SẢN PHẨM MỚI ---")
    product_id = input("Nhập mã sản phẩm (ID): ").strip()

    for item in inventory_list:
        if item['id'].lower() == product_id.lower():
            print("Mã sản phẩm đã tồn tại trong kho!")
            return

    name = input("Nhập tên hàng hóa: ").strip()
    if not name:
        print("Tên hàng hóa không được để trống!")
        return

    try:
        quantity = int(input("Nhập số lượng tồn kho ban đầu: "))
        if quantity < 0:
            print("Số lượng tồn kho không được âm!")
            return
    except ValueError:
        print("Số lượng phải là một số nguyên hợp lệ!")
        return

    new_product = {
        'id': product_id,
        'name': name,
        'quantity': quantity
    }
    inventory_list.append(new_product)
    print(f"Đã thêm sản phẩm '{name}' vào kho.")

def update_stock(inventory_list):
    print("\n--- CẬP NHẬT SỐ LƯỢNG TỒN KHO ---")
    product_id = input("Nhập mã sản phẩm (ID) cần cập nhật: ").strip()

    target_item = None
    for item in inventory_list:
        if item['id'].lower() == product_id.lower():
            target_item = item
            break

    if not target_item:
        print("Không tìm thấy mã sản phẩm này trong kho!")
        return

    print(f"Sản phẩm tìm thấy: {target_item['name']} (Số lượng hiện tại: {target_item['quantity']})")

    try:
        new_quantity = int(input("Nhập số lượng tồn kho mới: "))
        if new_quantity < 0:
            print("Số lượng tồn kho không được âm!")
            return
    except ValueError:
        print("Số lượng phải là một số nguyên hợp lệ!")
        return

    target_item['quantity'] = new_quantity
    print(f"Đã cập nhật số lượng mới cho '{target_item['name']}' là {new_quantity}.")

def main():
    while True:
        print("\n====== HỆ THỐNG QUẢN LÝ KHO HÀNG RIKKEI ======")
        print("1. Xem danh sách hàng tồn kho")
        print("2. Thêm sản phẩm mới vào kho")
        print("3. Cập nhật số lượng tồn kho")
        print("4. Thoát chương trình")
        print("==============================================")

        choice = input("Vui lòng chọn chức năng (1-4): ").strip()

        match choice:
            case '1':
                show_inventory(inventory)
            case '2':
                add_item(inventory)
            case '3':
                update_stock(inventory)
            case '4':
                print("\n Bạn đã thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 1 đến 4!")

if __name__ == "__main__":
    main()