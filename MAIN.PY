while True:

    try:
        choice = int(input("""
+==========================================+
|      HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK    |
+==========================================+
|                                          |
|  1. Nhập và phân tích thông tin video    |
|  2. Chuẩn hóa tên tài khoản              |
|  3. Kiểm tra tính hợp lệ của hashtag     |
|  4. Tìm kiếm và thay thế từ khóa mô tả   |
|  5. Thoát chương trình                   |
|                                          |
+==========================================+

> Mời bạn chọn chức năng (1-5): """))

        if choice < 1 or choice > 5:
            print("Chức năng không tồn tại!")
            continue

        match choice:

            case 1:
                
                # tên tk
                while True:
                    account_username = input("Tên tài khoản người đăng video: ").strip()
                    
                    if not account_username:
                        print("Tên tài khoản không được để trống")
                        continue
                    break
                        
                # tiêu đề video
                video_title = input("Nhập vào tiêu đề video: ").strip().title()
                
                # mô tả video
                while True:
                    video_description = input("Mô tả video: ").strip()
                    
                    if not video_description:
                        print("Mô tả không được để trống")
                        continue
                    break
                
                
                # hashtag
                video_hashtag = input("Danh sách hashtag, cách nhau bởi dấu phẩy: ").strip().split(",")
                
                # xử lý dữ liệu
                print(f"Tên tài khoản: {account_username}")
                print(f"Tiêu đề video: {video_title}")
                print(f"Độ dài mô tả video: {len(video_description)}")
                print(f"Số lượng từ: {len(video_description)}")
                print(f"Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {video_hashtag}")
                print(f"Số lượng hashtag: {len(video_hashtag)}")
                print(f"Mô tả video được chuyển toàn bộ sang chữ thường: {video_description.lower()}")
                print(f"Mô tả video được chuyển toàn bộ sang chữ hoa: {video_description.upper()}")

            case 2:
                account_username =  input("Mời bạn nhập vào tài khoản ban đầu: ")

                # 2 dấu
                while "  " in account_username:
                    account_username = account_username.replace("  ", " ")

                while " " in account_username:
                    account_username = account_username.replace(" ", "")
                    
                    
                formatted_username = "@" + account_username
                print(formatted_username)
            case 3:
                # *** Chức năng 3: Kiểm tra hashtag hợp lệ
                input_hashtag = input("Kiểm tra tính hợp lệ của hashtag: ").strip()
                
                error_reason = ""
                is_valid = True
                
                # K dc rỗng
                if not input_hashtag:
                    is_valid = False
                    error_reason += "Lỗi lý do: Chuỗi rỗng"

                elif not input_hashtag.startswith("#"):
                    is_valid = False
                    error_reason += "Lỗi lý do: Hashtag không bắt đầu với '#'"
                    

                elif " " in input_hashtag:
                    is_valid = False
                    error_reason += "Lỗi lý do: Chuỗi rỗng"
                    

                elif len(input_hashtag) < 2:
                    is_valid = False
                    error_reason += "Lỗi lý do: Độ dài hashtag phải > 2"
                    

                elif not input_hashtag[1:].replace("_", "").isalnum():
                    is_valid = False
                    error_reason += "Lỗi lý do: chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #"
                    
                    
                # nếu hợp lệ thì in hợp lệ
                if is_valid:
                    print("Hashtag hợp lệ")
                else:
                    print("Không hợp lệ")
                    print(f"Lý do: {error_reason}")
                    
            case 4:
                # đếm số lần xuất hiện
                count_keyword_exists = video_description.lower().count(find_keyword.lower())
                # *** Chức năng 4: Tìm kiếm và thay thế từ khóa trong mô tả video
                # Từ khóa cần tìm
                find_keyword = input("Nhập vào từ khóa cần tìm trong mô tả: ").strip()
                replace_keyword = input("Nhập vào từ khóa cần thay thế: ").strip()

                if not find_keyword:
                    print("Từ khóa không được để trống")
                elif find_keyword not in video_description:
                    print("Từ khóa không tồn tại trong mô tả video")
                else:
                    new_description = video_description.replace(find_keyword, replace_keyword)
                    
                
                print(f"Số lần từ khóa xuất hiện: {count_keyword_exists}")
                print("\n--- MÔ TẢ SAU KHI THAY THẾ ---")
                print(new_description)
            case 5:
                print("Đã thoát chương trình!")
                break

    except ValueError:
        print("Vui lòng nhập số từ 1 đến 5!")