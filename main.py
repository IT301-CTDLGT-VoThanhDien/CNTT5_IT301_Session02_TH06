"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Một dòng giao dịch: "GD001 | THU | 450.000đ"."""
    code, kind, amount = tx
    return f"{code} | {kind} | {money(amount)}"


def view_menu(book):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm số dư sau mỗi giao dịch; 2 k giao dịch gần nhất (mới nhất trước)."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        for tx, current in zip(book, running_balances(book)):
            print(f"{format_tx(tx)} | số dư {money(current)}")
    elif choice == "2":
        try:
            k = int(input("Số giao dịch: "))
            if k <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        for tx in reversed(book[-k:]):
            print(format_tx(tx))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Chức năng 2: hỏi loại và số tiền; in mã mới và số dư hoặc "Lỗi: <thông báo>"."""
    kind_text = input("Loại (THU/CHI): ")
    amount_text = input("Số tiền (đồng): ")
    try:
        tx = add_tx(book, kind_text, amount_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")


def report_menu(book):
    """Chức năng 3, menu phụ: 1 tổng thu, tổng chi, số dư; 2 top 3 khoản chi lớn nhất."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    choice = input("Chọn báo cáo: ").strip()
    if choice == "1":
        income, expenses, current = totals(book)
        print(f"Tổng thu: {money(income)} | Tổng chi: {money(expenses)} | Số dư: {money(current)}")
    elif choice == "2":
        expenses = top_expenses(book, 3)
        if not expenses:
            print("Chưa có khoản chi nào.")
        for rank, tx in enumerate(expenses, start=1):
            print(f"{rank}. {format_tx(tx)}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000."""
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    previous_ms = None
    for n, elapsed_ms, size in benchmark(SIZES):
        time_text = f"{elapsed_ms:.2f}"
        if previous_ms is not None:
            time_text += f" (x{elapsed_ms / previous_ms:.1f})"
        print(f"{n} | {time_text} | {size}")
        previous_ms = elapsed_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    book = make_book()
    try:
        while True:
            show_menu()
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                view_menu(book)
            elif choice == "2":
                add_menu(book)
            elif choice == "3":
                report_menu(book)
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
    except (EOFError, KeyboardInterrupt):
        print()
    print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")


if __name__ == "__main__":
    main()
