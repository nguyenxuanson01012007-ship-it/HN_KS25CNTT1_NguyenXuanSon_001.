products = [
    {
        "id":"SP001",
        "name":"Chuôt khong day Logitech",
        "price":250000,
        "quantity":15,
        "sefety_stock":20,
        "total_warehouse":3750000,
        "status":"Cảnh báo"
    }
]

def display_product():

    if len(products) == 0:
        print("Chưa có sản phẩm nào trong kho ! ")
        return

    print("                                 Danh sách sản phẩm      ")
    print("-"*100)
    print(f"| {'Mã đơn hàng':<5} | {'Tên sản phẩm':<25} | {'Giá':<10} | {'Số lượng':<10} | {'Định mức':<10} | {'Tổng tồn kho':<10} | {'Trạng thái':<20}" )
    print("-"*100)
    for item in products:
        print(f"| {item['id']:<10} | {item['name']:<20} | {item['price']:10} | {item['quantity']:<10} | {item['sefety_stock']:<10} | {item['total_warehouse']:<10} | {item['status']:<20} |")
    print("-"*100)


def add_product():

    while True:
        new_id = input("Bạn hãy nhập ID: ").strip()

        if new_id == "":
            print("ID không được để trống !")
            break

        break
    while True:
        new_name = input("Mời bạn nhập tên sản phẩm: ").strip()

        if new_name == "":
            print("Tên không được để trống !")
            break
        break

    while True:
        try:
            new_price = int(input("Hãy nhập đơn giá: ").strip())
            if new_price == "":
               print("Không được để trống")
               break
        except ValueError :
             print("Bạn hãy nhập số nguyên ")

    while True:
        try:
            new_quantity = int(input("Hãy nhập số lượng tồn kho: ").strip())
            if new_quantity == "":
               print("Không được để trống")
               break
        except ValueError :
             print("Bạn hãy nhập số nguyên ")

    while True:
        try:
            new_sefety_stock = int(input("Hãy nhập định mức: ").strip())
            if new_sefety_stock == "":
               print("Không được để trống")
               break
        except ValueError :
             print("Bạn hãy nhập số nguyên ")
        
    new_total_warehouse = new_price * new_quantity

    if new_quantity == 0:
        new_status = "Hết hàng"
    elif new_quantity < new_sefety_stock:
        new_status = "Cảnh báo(Cần nhập thêm hàng)"
    elif new_quantity // new_sefety_stock == 3:
        new_status = "An toàn"
    else:
         new_status = "Quá tải (Thặng dư)"

    new_produt = {
        "id":new_id,
        "name":new_name,
        "price":new_price,
        "quantity":new_quantity,
        "sefety_stock":new_sefety_stock,
        "total_warehouse":new_total_warehouse,
        "status":new_status
    }

    products.append(new_produt)
    print("Thêm thành công")

def delete_product(products):
    find = input("Hãy nhập id cần xóa").strip()

    flag = False

    for item in products:
        if item['id'] == find:
            products.remove(item)
            print("Xóa thành công")
            flag = True
            break

    if not flag:
        print("Không tì thấy nhân viên")
    

while True:

    print("""
            \n====QUẢN LÝ KHO HÀNG====
            1. Hiển thị danh sách
            2. Thêm sản phẩm
            3. Cập nhật sản phẩm
            4. Xóa sản phẩm
            5. Tìm kiếm sản phẩm
            6. Thống kê trạng thái sản phẩm
            7. Phân loại trạng thái
            8. Thoát
    """)

    choice = input("Mời bạn nhập lựa chọn(1- 8): ")

    if choice == "1":
        display_product()
    elif choice == "2":
        add_product()
    elif choice == "3":
        print("Không đủ thời giam em làm ạ")
    elif choice == "4":
        delete_product(products)
    elif choice == "5":
        print("Không đủ thời giam em làm ạ")
    elif choice == "6":
        print("Không đủ thời giam em làm ạ")
    elif choice == "7":
        print("Không đủ thời giam em làm ạ")
    elif choice == "8":
        print("Bạn đã thoát chương trình!")
        break
    else:
        print("Đã lỗi - Vui lòng nhập lại !")
