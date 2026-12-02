"""Chương trình menu dòng lệnh cho kho sách Fahasa. Chạy: python main.py"""
from kho_sach import (
    add_book,
    add_stock,
    find_book,
    format_book,
    make_books,
    money,
    sell_book,
    stock_summary,
    top_stock,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def show_books(books):
    """Chức năng 1: mỗi đầu sách một dòng có số thứ tự, rồi dòng tổng; kho rỗng in "Kho sách đang trống."."""
    if not books:
        print("Kho sách đang trống.")
        return
    for index, book in enumerate(books, start=1):
        print(f"{index}. {format_book(book)}")
    book_count, total_quantity, total_value = stock_summary(books)
    print(
        f"Tổng: {book_count} đầu sách, {total_quantity} cuốn, "
        f"trị giá {money(total_value)}"
    )


def receive_menu(books):
    """Chức năng 2: hỏi mã; mã đã có thì chỉ hỏi số lượng nhập thêm, mã mới thì hỏi tên, giá, số lượng."""
    code = input("Mã sách: ").strip()
    if not code:
        print("Lỗi: Mã sách không được để trống")
        return

    existing_book = find_book(books, code)
    if existing_book is not None:
        print(f"Mã đã có: {existing_book[1]} (tồn {existing_book[2]}).")
        quantity_text = input("Số lượng nhập thêm: ")
        try:
            new_quantity = add_stock(existing_book, quantity_text)
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        print(f"Đã cộng thêm sách. Tồn mới: {new_quantity}.")
        return

    title = input("Tên sách: ")
    price_text = input("Giá bán: ")
    quantity_text = input("Số lượng: ")
    try:
        book = add_book(books, code, title, price_text, quantity_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã thêm sách mới {book[0]}. Kho có {len(books)} đầu sách.")


def sell_menu(books):
    """Chức năng 3: hỏi mã và số lượng bán; in kết quả hoặc "Lỗi: <thông báo>"."""
    code = input("Mã sách: ")
    quantity_text = input("Số lượng bán: ")
    try:
        book = sell_book(books, code, quantity_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã bán. {book[1]} còn {book[2]} cuốn.")


def top_menu(books):
    """Chức năng 4: in "Top 3 sách tồn nhiều nhất:" và các dòng có số thứ tự; kho rỗng in "Kho sách đang trống."."""
    if not books:
        print("Kho sách đang trống.")
        return
    print("Top 3 sách tồn nhiều nhất:")
    for index, book in enumerate(top_stock(books, 3), start=1):
        print(f"{index}. {format_book(book)}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5, gọi chức năng tương ứng; lựa chọn sai in thông báo và hỏi lại."""
    books = make_books()
    while True:
        show_menu()
        try:
            choice = input("Lựa chọn: ").strip()
        except EOFError:
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            return
        if choice == "1":
            show_books(books)
        elif choice == "2":
            receive_menu(books)
        elif choice == "3":
            sell_menu(books)
        elif choice == "4":
            top_menu(books)
        elif choice == "5":
            print("Đã đóng sổ kho. Hẹn gặp lại!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
