from lich_su_xem import make_history, watch, undo_last, import_old


def print_menu():
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    history = make_history()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            print("1. Mới nhất trước  2. Cũ nhất trước")
            sub = input("Chọn thứ tự: ").strip()
            if sub == "1":
                print(history.to_text_backward())
                print(f"{history.size} mục")
            elif sub == "2":
                print(history.to_text())
                print(f"{history.size} mục")
            else:
                print("Lựa chọn không hợp lệ.")

        elif choice == "2":
            title = input("Tên phim: ")
            try:
                clean, evicted = watch(history, title)
                print(f"Đã ghi {clean} vào lịch sử.")
                if evicted is not None:
                    print(f"Đã bỏ mục cũ nhất: {evicted}.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "3":
            try:
                removed = undo_last(history)
                print(f"Đã xóa {removed} khỏi lịch sử.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "4":
            title = input("Tên phim cũ: ")
            try:
                clean = import_old(history, title)
                print(f"Đã nhập {clean} vào đầu lịch sử.")
            except ValueError as e:
                print(f"Lỗi: {e}")

        elif choice == "5":
            print("Hẹn gặp lại trên Galaxy Play!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()