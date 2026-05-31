product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for index, prod in enumerate(product_list, start=1):
                qty = prod["quantity"]
                if qty == 0:
                    status = "Hết hàng"
                elif qty <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "
                      f"Giá: {prod['price']} | Tồn kho: {qty} | Đã bán: {prod['sold']} | Trạng thái: {status}")
    elif choice == "2":
        input_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper() # Bẫy 1: Chuẩn hóa chuỗi
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == input_id:
                found_product = prod
                break
        if found_product is None:
            print("Không tìm thấy sản phẩm cần bán")
        else:
            quantity_str = input("Nhập số lượng khách mua: ").strip()
            if not quantity_str.isdigit() or int(quantity_str) <= 0:
                print("Số lượng mua không hợp lệ")
            else:
                buy_quantity = int(quantity_str)
                if buy_quantity > found_product["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                else:
                    found_product["quantity"] -= buy_quantity
                    found_product["sold"] += buy_quantity
                    total_payment = buy_quantity * found_product["price"]
                    
                    print(f"Bán thành công! Khách cần thanh toán: {total_payment} VND")
                    
    elif choice == "3":
        input_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper() # Bẫy 1: Chuẩn hóa chuỗi
        
        found_product = None
        for prod in product_list:
            if prod["product_id"] == input_id:
                found_product = prod
                break
                
        if found_product is None:
            print("Không tìm thấy sản phẩm cần Nhập kho")
        else:
            quantity_str = input("Nhập số lượng nhập thêm: ").strip()
            
            if not quantity_str.isdigit() or int(quantity_str) <= 0:
                print("Số lượng Nhập kho không hợp lệ")
            else:
                import_quantity = int(quantity_str)
                found_product["quantity"] += import_quantity
                print(f"Nhập kho thành công! Số lượng tồn kho mới của {found_product['product_name']} là: {found_product['quantity']}")

    elif choice == "4":
        total_revenue = 0
        has_sales = False
        best_selling_product = None
        max_sold_qty = -1
        for prod in product_list:
            if prod["sold"] > 0:
                has_sales = True
                break
                
        if not has_sales:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            for index, prod in enumerate(product_list, start=1):
                prod_revenue = prod["price"] * prod["sold"]
                total_revenue += prod_revenue
                
                print(f"{index}. {prod['product_name']} | Đã bán: {prod['sold']} | Doanh thu: {prod_revenue}")
                
                if prod["sold"] > max_sold_qty:
                    max_sold_qty = prod["sold"]
                    best_selling_product = prod["product_name"]
            
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_selling_product}")

    elif choice == "5":
        print("Thoát chương trình.")
        break
        
    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')