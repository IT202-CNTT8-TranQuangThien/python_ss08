
sender_phone = ""
receiver_phone = ""
delivery_note = ""

while True:
    print("+==========================================================+")
    print("|          HỆ THỐNG QUẢN LÝ NỘI DUNG ĐƠN HÀNG GRAB EXPRESS |")
    print("+==========================================================+")
    print("| 1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê          |")
    print("| 2. Chuẩn hóa mã đơn hàng                                 |")
    print("| 3. Ẩn số điện thoại khách hàng                           |")
    print("| 4. Tìm kiếm và thay thế từ khóa trong ghi chú đơn hàng   |")
    print("| 5. Thoát chương trình                                    |")
    print("+==========================================================+")
    choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            # Nhập dữ liệu và bắt bẫy dữ liệu rỗng (Bẫy 1)
            sender_name = input("Tên người gửi: ").strip()
            if sender_name == "":
                print("Lỗi: Tên người gửi không được bỏ trống!")
                continue

            sender_phone = input("Số điện thoại người gửi: ").strip()
            if sender_phone == "":
                print("Lỗi: Số điện thoại người gửi không được bỏ trống!")
                continue

            pickup_address = input("Địa chỉ lấy hàng: ").strip()
            if pickup_address == "":
                print("Lỗi: Địa chỉ lấy hàng không được bỏ trống!")
                continue

            receiver_name = input("Tên người nhận: ").strip()
            if receiver_name == "":
                print("Lỗi: Tên người nhận không được bỏ trống!")
                continue

            receiver_phone = input("Số điện thoại người nhận: ").strip()
            if receiver_phone == "":
                print("Lỗi: Số điện thoại người nhận không được bỏ trống!")
                continue

            delivery_address = input("Địa chỉ giao hàng: ").strip()
            if delivery_address == "":
                print("Lỗi: Địa chỉ giao hàng không được bỏ trống!")
                continue

            delivery_note = input("Ghi chú giao hàng: ").strip()
            if delivery_note == "":
                print("Lỗi: Ghi chú giao hàng không được bỏ trống!")
                continue

            while "  " in pickup_address:
                pickup_address = pickup_address.replace("  ", " ")
            while "  " in delivery_address:
                delivery_address = delivery_address.replace("  ", " ")

            note_word_count = len(delivery_note.split())

            print("\n--- BÁO CÁO THỐNG KÊ ĐƠN HÀNG ---")
            print(f"Tên người gửi: {sender_name.title()}")
            print(f"Tên người nhận: {receiver_name.title()}")
            print(f"Địa chỉ lấy hàng: {pickup_address}")
            print(f"Địa chỉ giao hàng: {delivery_address}")
            print(f"Ghi chú giao hàng: {delivery_note}")
            print(f"Độ dài ghi chú giao hàng: {len(delivery_note)}")
            print(f"Số lượng từ trong ghi chú giao hàng: {note_word_count}")
            print(f"Ghi chú giao hàng dạng chữ thường: {delivery_note.lower()}")
            print(f"Ghi chú giao hàng dạng chữ hoa: {delivery_note.upper()}")

        case "2":
            order_code_initial = input("Nhập mã đơn hàng ban đầu: ")


            normalized_code = order_code_initial.strip().upper()


            while "  " in normalized_code:
                normalized_code = normalized_code.replace("  ", " ")
            normalized_code = normalized_code.replace(" ", "-")


            if not normalized_code.startswith("GRAB-"):
                normalized_code = "GRAB-" + normalized_code

            print(f'Mã đơn hàng sau khi được chuẩn hóa: "{normalized_code}"')

        case "3":

            if sender_phone == "" or receiver_phone == "":
                print("Lỗi: Chưa có dữ liệu số điện thoại hệ thống. Vui lòng chạy Chức năng 1 trước!")
                continue

            if not sender_phone.isdigit():
                print("Số điện thoại không hợp lệ")
                continue
            if len(sender_phone) != 10:
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                continue


            if not receiver_phone.isdigit():
                print("Số điện thoại không hợp lệ")
                continue
            if len(receiver_phone) != 10:
                print("Số điện thoại không hợp lệ: Số điện thoại phải có đúng 10 ký tự")
                continue


            masked_sender = sender_phone[0:3] + "*****" + sender_phone[8:10]
            masked_receiver = receiver_phone[0:3] + "*****" + receiver_phone[8:10]

            print("\n--- THÔNG TIN SỐ ĐIỆN THOẠI ĐÃ ẨN ---")
            print(f"SĐT người gửi: {masked_sender}")
            print(f"SĐT người nhận: {masked_receiver}")

        case "4":
            # Bẫy 4: Chưa nhập ghi chú nhưng chọn chức năng tìm kiếm
            if delivery_note == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
            else:
                search = input("Từ khóa cần tìm: ").strip()
                replace = input("Nhập vào từ khóa thay thế: ").strip()

                check_search = delivery_note.find(search)
                count_search = delivery_note.count(search)

                if check_search != -1:
                    delivery_note_new = delivery_note.replace(search, replace)
                    delivery_note = delivery_note_new

                    print(f"Số lần xuất hiện của từ khóa: {count_search}")
                    print(f"Ghi chú đơn hàng sau khi thay thế:\n{delivery_note_new}")
                else:
                    print("Không tìm thấy từ khóa cần tìm trong ghi chú giao hàng!")

        case "5":
            print("Thoát chương trình")
            break

        case _:

            print("Lựa chọn không hợp lệ! Vui lòng nhập lại một số từ 1 đến 5.")