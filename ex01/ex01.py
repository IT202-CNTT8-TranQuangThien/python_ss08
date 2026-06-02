
while True:
    print('+====================================+')
    print('|  Hệ thống quản lí nội dung tiktok  |')
    print('+====================================+')
    print('1. Nhập và phân tích thông tin video |')
    print('2. Chuẩn hóa tên tài khoản           |')
    print('3. Kiểm tra tính hợp lệ của hashatg  |')
    print('4. Tìm kiếm và thay thế từ khóa trong mô tả |')
    print('5. Thoát chương trình                |')
    print('+====================================+')
    choice = input('Mời bạn chọn chức năng (1-5):')

    match choice:
        case "1":
            name_account = input('Tên tài khoản người đăng video: ').strip()
            title = input('Tiêu đề video: ').strip().title()
            depict = input('Mô tả video: ').strip()
            hashtag = input('Danh sách hashtag, cách nhau bởi dấu phẩy: ').strip()

            print(f'Tên tài khoản: {name_account}')
            print(f'Tiêu đề: {title}')
            print(f'Mô tả video: {depict}')
            print(f'Độ dài mô tả video: {len(depict)}')
            print(f'Số lượng từ trong mô tả video: {len(depict.split())}')
            print(f'Danh sách hashtag: {hashtag}')
            print(f'Số lượng từ hashtag: {len(hashtag.split())}')
            print(f'Mô tả video được chuyển toàn bộ sang chữ thường: {depict.lower()}')
            print(f'Mô tả video được chuyển toàn bộ sang chữ hoa: {depict.upper()}')

        case "2":
            name_account_initial = input('Tên tài khoản ban đầu: ')

            print(f'Tên tài khoản sau khi được chuẩn hóa: "@{name_account_initial.strip().lower()}"')
        case "3":
            hashtag_tets = input('Nhập vào một hashtag: ').strip()

            if hashtag_tets == "":
                print(f'Hashtag khong được rỗng: ')
            elif not hashtag_tets.startswith('#'):
                print(f'Hashtag phải bắt đầu bằng ký tự #')
            elif  len(hashtag_tets) < 2:
                print(f'Hashtag phải có ít nhất 2 kí tự bao gồm cả ký tự #')
            elif not hashtag_tets[1:].replace("_", "").isalnum():
                print(f'Hashtag chỉ nên sử dụng chữ cái hoặc chữ số sau ký tự #')
                #
            else:
                print('Hashtag hợp lệ!!!')
        case "4":
            search = input('Từ khóa cần tìm: ').strip()
            replace = input('Nhập vào từ khóa thay thế: ').strip()

            check_search = depict.find(search)
            count_search = depict.count(search)

            if check_search != -1:
                depict_new = depict.replace(search, replace)

                print(f'Mô tả sau khi thay thế: {depict_new}')
                print(f'số lần từ khóa cần tìm xuất hiện trong mô tả: {count_search}')
            else:
                print('Không tìm thấy từ khóa')

        case "5":
            print('Say bye!!!')
            break

