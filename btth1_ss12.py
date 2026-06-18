# Khởi tạo dữ liệu mẫu ban đầu theo yêu cầu nghiệp vụ
cart_items = [
    {
        "id": "P001", 
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon", 
        "number": 2, 
        "price": 150000
    }
]

def get_validated_number(prompt: str, allow_zero: bool = False) -> int:
    """
    Hàm trợ giúp ép kiểu số nguyên và xử lý các bẫy dữ liệu đầu vào.
    - Giải quyết Bẫy 3: Menu Validation / Nhập chữ hoặc ký tự lạ.
    - Giải quyết Bẫy 1: Ngăn chặn nhập số lượng <= 0 hoặc đơn giá < 0.
    """
    while True:
        try:
            value = int(input(prompt).strip())
            if allow_zero and value < 0:
                print("Lỗi: Giá trị không được nhỏ hơn 0. Vui lòng nhập lại!")
                continue
            elif not allow_zero and value <= 0:
                print("Lỗi: Số lượng phải lớn hơn 0. Vui lòng nhập lại!")
                continue
            return value
        except ValueError:
            print("Lỗi: Định dạng không hợp lệ! Vui lòng nhập một số nguyên.")

def main():
    while True:
        # Hiển thị Giao diện Menu CLI chính
        print("\n================ SHOPEE CART MANAGEMENT CLI ================")
        print("1. Xem chi tiết giỏ hàng và Tổng tiền")
        print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
        print("3. Cập nhật số lượng sản phẩm")
        print("4. Xóa sản phẩm khỏi giỏ hàng")
        print("5. Thoát chương trình")
        print("============================================================")
        
        # Sử dụng hàm validate để bắt lỗi nhập menu (Lựa chọn từ 1-5)
        choice = get_validated_number("Vui lòng chọn chức năng (1-5): ", allow_zero=False)
        
        # --- CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH ---
        if choice == 5:
            print("\nCảm ơn bạn đã sử dụng dịch vụ của Shopee. Tạm biệt!")
            break
            
        # --- CHỨC NĂNG 1: XEM CHI TIẾT GIỎ HÀNG VÀ TỔNG TIỀN ---
        elif choice == 1:
            if not cart_items:
                print("\n[Thông báo] Giỏ hàng của bạn đang trống.")
                continue
                
            print("\n" + "="*81)
            # Sử dụng kỹ thuật định dạng chuỗi (f-string alignment) để xuất bảng trực quan
            print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Số lượng':<10} | {'Đơn giá (VND)':<15} | {'Thành tiền (VND)':<15}")
            print("-"*81)
            
            total_quantity = 0
            total_amount = 0
            
            for item in cart_items:
                subtotal = item["number"] * item["price"]
                total_quantity += item["number"]
                total_amount += subtotal
                print(f"{item['id']:<10} | {item['name']:<25} | {item['number']:<10} | {item['price']:<15,} | {subtotal:<15,}")
                
            print("-"*81)
            print(f"{'TỔNG CỘNG':<10} | {'':<25} | {total_quantity:<10} | {'':<15} | {total_amount:<15,}")
            print("="*81)
            
        # --- CHỨC NĂNG 2: THÊM SẢN PHẨM MỚI HOẶC TĂNG SỐ LƯỢNG ---
        elif choice == 2:
            print("\n--- NHẬP THÔNG TIN SẢN PHẨM THÊM MỚI ---")
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            if not product_id:
                print("Lỗi: Mã sản phẩm không được để trống!")
                continue
                
            # Kiểm tra xem mã sản phẩm đã tồn tại trong giỏ hàng chưa
            found_item = None
            for item in cart_items:
                if item["id"] == product_id:
                    found_item = item
                    break
            
            if found_item:
                print(f"-> Phát hiện mã sản phẩm '{product_id}' đã có trong giỏ hàng ('{found_item['name']}').")
                # Bẫy 1 được xử lý tự động bên trong hàm nhờ tham số điều kiện
                new_quantity = get_validated_number("Nhập số lượng muốn cộng thêm: ", allow_zero=False)
                found_item["number"] += new_quantity
                print(f"-> Đã cộng dồn thành công! Số lượng hiện tại của sản phẩm là: {found_item['number']}")
            else:
                product_name = input("Nhập tên sản phẩm: ").strip()
                if not product_name:
                    print("Lỗi: Tên sản phẩm không được để trống!")
                    continue
                # Xử lý Bẫy 1: Đảm bảo số lượng > 0 và đơn giá >= 0
                quantity = get_validated_number("Nhập số lượng: ", allow_zero=False)
                price = get_validated_number("Nhập đơn giá (VND): ", allow_zero=True)
                
                # Thêm mới một dictionary sản phẩm vào cuối danh sách
                new_product = {
                    "id": product_id,
                    "name": product_name,
                    "number": quantity,
                    "price": price
                }
                cart_items.append(new_product)
                print(f"-> Đã thêm mới thành công sản phẩm '{product_name}' vào giỏ hàng.")

        # --- CHỨC NĂNG 3: CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---
        elif choice == 3:
            print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
            product_id = input("Nhập mã sản phẩm cần sửa đổi: ").strip().upper()
            
            # Tìm kiếm sản phẩm
            found_item = None
            for item in cart_items:
                if item["id"] == product_id:
                    found_item = item
                    break
            
            # Xử lý Bẫy 2: Nếu không tìm thấy mã
            if not found_item:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            else:
                print(f"Sản phẩm tìm thấy: {found_item['name']} (Số lượng hiện tại: {found_item['number']})")
                new_quantity = get_validated_number("Nhập số lượng mới cần thay đổi: ", allow_zero=False)
                found_item["number"] = new_quantity
                print(f"-> Cập nhật số lượng sản phẩm '{product_id}' thành {new_quantity} thành công!")

        # --- CHỨC NĂNG 4: XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---
        elif choice == 4:
            print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
            product_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
            
            # Tìm kiếm sản phẩm cần xóa
            found_item = None
            for item in cart_items:
                if item["id"] == product_id:
                    found_item = item
                    break
                    
            # Xử lý Bẫy 2: Nếu không tìm thấy mã để xóa
            if not found_item:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            else:
                # Xóa hoàn toàn dictionary sản phẩm khỏi list
                cart_items.remove(found_item)
                print(f"-> Đã xóa hoàn toàn sản phẩm '{product_id}' khỏi giỏ hàng thành công.")
                
        # Trường hợp nhập số nguyên nhưng nằm ngoài dải menu 1-5
        else:
            print("Lỗi: Lựa chọn không hợp lệ! Vui lòng chỉ chọn các số từ 1 đến 5.")

if __name__ == "__main__":
    main()