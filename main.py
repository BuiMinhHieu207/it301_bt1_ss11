"""Chương trình menu dòng lệnh soạn tin nhắn Zalo. Chạy: python main.py"""
from soan_tin import Draft, type_word, delete_word, undo, redo


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALO - SOẠN TIN NHẮN =====")
    print("1. Xem tin nhắn")
    print("2. Gõ một từ")
    print("3. Xóa từ cuối")
    print("4. Hoàn tác")
    print("5. Làm lại")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu được thông báo và tiếp tục."""
    draft = Draft()

    # Khởi tạo nội dung ban đầu như ba thao tác gõ để có thể hoàn tác từng từ.
    type_word(draft, "Chào")
    type_word(draft, "anh")
    type_word(draft, "Hùng")

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print(f"Tin nhắn: {draft.text()}")
        elif choice == "2":
            word = input("Từ: ")
            try:
                type_word(draft, word)
                print(f"Tin nhắn: {draft.text()}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                word = delete_word(draft)
                print(f'Đã xóa "{word}". Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            try:
                action_type, word = undo(draft)
                print(f'Đã hoàn tác ({action_type} "{word}"). Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "5":
            try:
                action_type, word = redo(draft)
                print(f'Đã làm lại ({action_type} "{word}"). Tin nhắn: {draft.text()}')
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "6":
            print("Đã lưu bản nháp. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
