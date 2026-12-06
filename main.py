"""Chương trình menu dòng lệnh quầy đổi tiền Tết Vietcombank. Chạy: python main.py"""
from doi_tien import money, parse_amount, count_ways_v1, count_ways_v2, fewest_notes, benchmark

AMOUNTS = (500000, 1000000, 1500000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETCOMBANK HOÀN KIẾM - ĐỔI TIỀN MỚI =====")
    print("1. Phương án ít tờ nhất")
    print("2. Số cách đổi")
    print("3. Lịch sử đổi trong phiên")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Phần triển khai menu hoàn thiện từ khung ban đầu.
    history = []

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                amount = parse_amount(input("Số tiền đổi (đồng): "))
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            notes = fewest_notes(amount)
            description = ", ".join(
                f"{count} tờ {money(denom)}" for denom, count in notes
            )
            print(f"Đổi: {description}")
            history.append(amount)
        elif choice == "2":
            print("1. Giải pháp 1  2. Giải pháp 2")
            solution = input("Chọn giải pháp: ").strip()
            if solution not in ("1", "2"):
                print("Lựa chọn không hợp lệ.")
                continue

            try:
                amount = parse_amount(input("Số tiền đổi (đồng): "))
            except ValueError as error:
                print(f"Lỗi: {error}")
                continue

            counter = count_ways_v1 if solution == "1" else count_ways_v2
            print(f"Có {counter(amount)} cách đổi {money(amount)}.")
        elif choice == "3":
            if not history:
                print("Chưa có lượt đổi nào.")
            else:
                for amount in history:
                    print(f"Đã đổi: {money(amount)}")
        elif choice == "4":
            print("số tiền | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for amount, v1_ms, v2_ms in benchmark(AMOUNTS):
                print(f"{money(amount)} | {v1_ms:.2f} | {v2_ms:.2f}")
        elif choice == "5":
            print("Chúc mừng năm mới! Hẹn gặp lại.")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
