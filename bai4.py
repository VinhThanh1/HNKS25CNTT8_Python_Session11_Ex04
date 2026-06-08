# (1) Phân tích & Thiết kế giải pháp
# Input:
# - Lựa chọn menu (str)
# - Mã sản phẩm (str)
# - Số lượng mua/nhập kho (số nguyên dương)
#
# Output:
# - Danh sách sản phẩm
# - Thông báo bán hàng, nhập kho
# - Báo cáo doanh thu
#
# Giải pháp:
# - Dùng list chứa dictionary để quản lý sản phẩm
# - Dùng strip() và upper() để chuẩn hóa mã sản phẩm
# - Dùng isdigit() kiểm tra dữ liệu số
# - Dùng vòng lặp while để hiển thị menu
#
# Thuật toán:
# 1. Hiển thị menu
# 2. Nhận lựa chọn
# 3. Thực hiện chức năng tương ứng
# 4. Kiểm tra dữ liệu hợp lệ
# 5. Lặp lại đến khi chọn 5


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

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            for i in range(len(product_list)):
                product = product_list[i]

                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{i+1}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        product_id = input(
            "Nhập mã sản phẩm khách muốn mua: "
        ).strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Không tìm thấy sản phẩm cần bán")
            continue

        buy_quantity = input("Nhập số lượng khách mua: ").strip()

        if not buy_quantity.isdigit():
            print("Số lượng mua không hợp lệ")
            continue

        buy_quantity = int(buy_quantity)

        if buy_quantity <= 0:
            print("Số lượng mua không hợp lệ")
            continue

        if buy_quantity > found_product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue

        found_product["quantity"] -= buy_quantity
        found_product["sold"] += buy_quantity

        total_price = buy_quantity * found_product["price"]

        print("Bán hàng thành công")
        print("Khách cần thanh toán:", total_price)

    elif choice == "3":
        product_id = input(
            "Nhập mã sản phẩm cần nhập thêm: "
        ).strip().upper()

        found_product = None

        for product in product_list:
            if product["product_id"] == product_id:
                found_product = product
                break

        if found_product is None:
            print("Không tìm thấy sản phẩm cần nhập kho")
            continue

        import_quantity = input(
            "Nhập số lượng nhập thêm: "
        ).strip()

        if not import_quantity.isdigit():
            print("Số lượng nhập kho không hợp lệ")
            continue

        import_quantity = int(import_quantity)

        if import_quantity <= 0:
            print("Số lượng nhập kho không hợp lệ")
            continue

        found_product["quantity"] += import_quantity

        print("Nhập kho thành công")

    elif choice == "4":
        total_revenue = 0
        best_seller = None
        max_sold = 0

        has_revenue = False

        for product in product_list:
            if product["sold"] > 0:
                has_revenue = True
                break

        if not has_revenue:
            print("Chưa có doanh thu phát sinh.")
            continue

        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        for i in range(len(product_list)):
            product = product_list[i]

            revenue = product["price"] * product["sold"]
            total_revenue += revenue

            print(
                f"{i+1}. {product['product_name']} | "
                f"Đã bán: {product['sold']} | "
                f"Doanh thu: {revenue}"
            )

            if product["sold"] > max_sold:
                max_sold = product["sold"]
                best_seller = product["product_name"]

        print("\nTổng doanh thu:", total_revenue)
        print("Sản phẩm bán chạy nhất:", best_seller)

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")