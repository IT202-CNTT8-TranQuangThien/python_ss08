all_vouchers = ""
description = ""

while True:
    print("+==========================================================+")
    print("|          HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE       |")
    print("+==========================================================+")
    print("| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê          |")
    print("| 2. Chuẩn hóa tên shop                                    |")
    print("| 3. Kiểm tra mã giảm giá hợp lệ                           |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm    |")
    print("| 5. Thoát chương trình                                    |")
    print("+==========================================================+")
    choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            shop_name = input("Tên shop: ").strip()

            if shop_name == "":
                print("Lỗi: Tên shop không được bỏ trống!")
                continue

            product_name = input("Tên sản phẩm: ").strip().title()

            description = input("Mô tả sản phẩm: ").strip()

            if description == "":
                print("Lỗi: Mô tả sản phẩm không được rỗng!")
                continue

            category = input("Danh mục sản phẩm: ").strip().lower()
            keywords = input("Danh sách từ khóa tìm kiếm, cách nhau bởi dấu phẩy: ").strip()

            if keywords == "":
                keyword_count = 0
            else:
                keyword_count = keywords.count(",") + 1

            print("\n--- BÁO CÁO THỐNG KÊ SẢN PHẨM ---")
            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {product_name}")
            print(f"Mô tả sản phẩm: {description}")
            print(f"Độ dài mô tả sản phẩm: {len(description)}")
            print(f"Danh mục sản phẩm: {category}")
            print(f"Danh sách từ khóa: {keywords}")
            print(f"Số lượng từ khóa tìm kiếm: {keyword_count}")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {description.lower()}")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {description.upper()}")

        case "2":
            shop_name_initial = input("Tên shop ban đầu: ")

            normalized_shop = shop_name_initial.strip().lower()

            while "  " in normalized_shop:
                normalized_shop = normalized_shop.replace("  ", " ")
            normalized_shop = normalized_shop.replace(" ", "-")

            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop

            print(f'Tên shop sau khi được chuẩn hóa: "{normalized_shop}"')

        case "3":
            voucher_test = input("Nhập vào một mã giảm giá: ")

            if voucher_test == "":
                print("Lỗi: Mã giảm giá không được rỗng!")
            elif " " in voucher_test:
                print("Lỗi: Mã giảm giá không được chứa khoảng trắng!")
            elif not (6 <= len(voucher_test) <= 12):
                print("Lỗi: Mã giảm giá phải có độ dài từ 6 đến 12 ký tự!")
            elif not voucher_test.isupper():
                print("Lỗi: Mã giảm giá phải được viết hoa toàn bộ!")
            elif not voucher_test.isalnum():
                print("Lỗi: Mã giảm giá chỉ được chứa chữ cái và chữ số!")
            elif not voucher_test.startswith("SALE"):
                print("Lỗi: Mã giảm giá phải bắt đầu bằng chuỗi SALE!")
            else:
                print("Mã giảm giá hợp lệ")

                if all_vouchers == "":
                    all_vouchers = voucher_test
                else:
                    all_vouchers = all_vouchers + ", " + voucher_test

                print(f"Danh sách mã giảm giá hiện tại: {all_vouchers}")

        case "4":
            if description == "":
                print("Lỗi: Chưa có dữ liệu mô tả sản phẩm. Vui lòng chạy Chức năng 1 trước!")
            else:
                search = input("Từ khóa cần tìm: ").strip()
                replace = input("Nhập vào từ khóa thay thế: ").strip()

                check_search = description.find(search)
                count_search = description.count(search)

                if check_search != -1:
                    description_new = description.replace(search, replace)
                    description = description_new

                    print(f"Số lần xuất hiện của từ khóa: {count_search}")
                    print(f"Mô tả sau khi thay thế:\n{description_new}")
                else:
                    print("Không tìm thấy từ khóa cần tìm trong mô tả sản phẩm!")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")