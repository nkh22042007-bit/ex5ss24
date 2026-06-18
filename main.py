"""
===================================================================
TÀI LIỆU THIẾT KẾ LỚP BISTROTABLE
===================================================================

1. Class Attributes (Thuộc tính Lớp):
   - Tên biến: _vat_rate
   - Ý nghĩa:
     Đây là thuế suất VAT áp dụng chung cho toàn bộ nhà hàng.
     Vì VAT là chính sách chung, mọi bàn khi thanh toán đều dùng cùng
     một tỷ lệ thuế, nên đặt ở cấp độ Class Attribute.

2. Instance Attributes (Thuộc tính Đối tượng):
   - Quyền Public:
     + capacity: Sức chứa tối đa của bàn.

   - Quyền Private (Có dấu __):
     + __table_id:
       Mã số bàn, ví dụ TB01, TB02. Được để private nhằm tránh bị sửa trực tiếp
       từ bên ngoài chương trình.
     + __current_bill:
       Số tiền tạm tính hiện tại của bàn. Được để private để nhân viên không thể
       tự ý sửa hóa đơn trực tiếp. Mọi thay đổi phải thông qua order_dish(),
       cancel_dish() hoặc checkout().

3. Methods (Các Phương thức):
   - Hàm khởi tạo __init__(self, table_id, capacity):
     Khởi tạo mã bàn, sức chứa và hóa đơn ban đầu bằng 0.

   - Getters (@property):
     + table_id:
       Cho phép đọc mã bàn nhưng không cho sửa trực tiếp.
     + current_bill:
       Cho phép đọc số tiền tạm tính nhưng không cho sửa trực tiếp.
     + status:
       Tính động trạng thái bàn dựa vào __current_bill.
       Nếu __current_bill == 0 thì bàn đang trống.
       Nếu __current_bill > 0 thì bàn có khách.
     + total_payment:
       Tính tổng tiền cần thanh toán = tiền tạm tính * (1 + VAT).

   - Instance Methods:
     + order_dish(amount):
       Cộng tiền món mới vào hóa đơn tạm tính.
     + cancel_dish(amount):
       Giảm trừ hóa đơn khi hủy món hoặc nhà bếp gặp sự cố.
       Không cho giảm quá số tiền hiện tại.
     + checkout():
       Trả về thông tin hóa đơn thanh toán, sau đó reset __current_bill về 0.

   - Class Methods:
     + get_vat_rate(cls):
       Lấy thuế suất VAT hiện tại.
     + update_vat_rate(cls, new_rate):
       Cập nhật VAT chung cho toàn hệ thống.

   - Static Methods:
     + normalize_table_id(table_id):
       Chuẩn hóa mã bàn về chữ hoa.
     + is_valid_table_id(table_id):
       Kiểm tra mã bàn phải bắt đầu bằng TB và có độ dài ít nhất 3 ký tự.

===================================================================
"""


class BistroTable:

    # Class Attribute: VAT chung toàn nhà hàng
    _vat_rate = 0.08

    def __init__(self, table_id: str, capacity: int):
        self.__table_id = table_id
        self.capacity = capacity
        self.__current_bill = 0

    # -------------------------------
    # PROPERTY - GETTER
    # -------------------------------

    @property
    def table_id(self) -> str:
        return self.__table_id

    @property
    def current_bill(self) -> int:
        return self.__current_bill

    @property
    def status(self) -> str:
        if self.__current_bill == 0:
            return "Đang trống"
        else:
            return "Có khách"

    @property
    def total_payment(self) -> float:
        return self.__current_bill * (1 + BistroTable._vat_rate)

    # -------------------------------
    # INSTANCE METHODS
    # -------------------------------

    def order_dish(self, amount: int):
        self.__current_bill += amount

    def cancel_dish(self, amount: int) -> bool:
        if amount > self.__current_bill:
            return False

        self.__current_bill -= amount
        return True

    def checkout(self):
        bill_before_tax = self.__current_bill
        vat_rate = BistroTable._vat_rate
        total_payment = self.total_payment

        self.__current_bill = 0

        return bill_before_tax, vat_rate, total_payment

    # -------------------------------
    # CLASS METHODS
    # -------------------------------

    @classmethod
    def get_vat_rate(cls) -> float:
        return cls._vat_rate

    @classmethod
    def update_vat_rate(cls, new_rate: float):
        cls._vat_rate = new_rate

    # -------------------------------
    # STATIC METHODS
    # -------------------------------

    @staticmethod
    def normalize_table_id(table_id: str) -> str:
        return table_id.strip().upper()

    @staticmethod
    def is_valid_table_id(table_id: str) -> bool:
        table_id = table_id.strip().upper()

        if not table_id.startswith("TB"):
            return False

        if len(table_id) < 3:
            return False

        return True


def find_table_by_id(table_records: list, table_id: str):
    table_id = BistroTable.normalize_table_id(table_id)

    for table in table_records:
        if table.table_id == table_id:
            return table

    return None


def show_tables(table_records: list):
    print("\n--- SƠ ĐỒ BÀN ĂN RIKKEI BISTRO ---")

    for index, table in enumerate(table_records, start=1):
        print(
            f"{index}. "
            f"Mã bàn: {table.table_id:<4} | "
            f"Sức chứa: {table.capacity:<2} người | "
            f"Tạm tính: {table.current_bill:>10,}đ | "
            f"Trạng thái: {table.status}"
        )

    print("----------------------------------")


def order_dish_feature(table_records: list):
    print("\n--- GỌI MÓN MỚI ---")

    table_id = input("Nhập mã bàn gọi món: ").strip()

    if not BistroTable.is_valid_table_id(table_id):
        print("Mã bàn không hợp lệ!")
        return

    table_id = BistroTable.normalize_table_id(table_id)
    table = find_table_by_id(table_records, table_id)

    if table is None:
        print("Không tìm thấy mã bàn trong hệ thống!")
        return

    while True:
        try:
            amount = int(input("Nhập giá tiền món ăn mới: "))

            if amount <= 0:
                print("Vui lòng nhập số tiền là một số nguyên dương!")
                continue

            break

        except ValueError:
            print("Vui lòng nhập số tiền là một số nguyên dương!")

    table.order_dish(amount)

    print(f">> Thành công: Đã ghi nhận món ăn {amount:,}đ vào Bàn '{table.table_id}'.")
    print(f">> Số tiền tạm tính hiện tại của bàn: {table.current_bill:,}đ.")


def cancel_dish_feature(table_records: list):
    print("\n--- HỦY MÓN / GIẢM TRỪ HÓA ĐƠN ---")

    table_id = input("Nhập mã bàn cần hủy món: ").strip()

    if not BistroTable.is_valid_table_id(table_id):
        print("Mã bàn không hợp lệ!")
        return

    table_id = BistroTable.normalize_table_id(table_id)
    table = find_table_by_id(table_records, table_id)

    if table is None:
        print("Không tìm thấy mã bàn trong hệ thống!")
        return

    while True:
        try:
            amount = int(input("Nhập giá trị món muốn giảm trừ: "))

            if amount <= 0:
                print("Vui lòng nhập số tiền là một số nguyên dương!")
                continue

            break

        except ValueError:
            print("Vui lòng nhập số tiền là một số nguyên dương!")

    is_success = table.cancel_dish(amount)

    if not is_success:
        print("Lỗi: Số tiền giảm trừ vượt quá giá trị hóa đơn hiện tại!")
        return

    print(f">> Thành công: Đã giảm trừ {amount:,}đ khỏi Bàn '{table.table_id}' do sự cố bếp.")
    print(f">> Số tiền tạm tính còn lại: {table.current_bill:,}đ.")

    if table.current_bill == 0:
        print(f">> Bàn '{table.table_id}' hiện đã chuyển về trạng thái Đang trống.")


def update_vat_rate_feature():
    print("\n--- CẬP NHẬT THUẾ SUẤT VAT TOÀN NHÀ HÀNG ---")
    print(f"[HỆ THỐNG] Thuế suất VAT hiện tại là: {BistroTable.get_vat_rate() * 100:.0f}% ({BistroTable.get_vat_rate()})")

    while True:
        try:
            new_rate = float(input("Nhập thuế suất VAT mới (ví dụ: 0.1 cho 10%): "))

            if new_rate < 0.0 or new_rate > 0.2:
                print("Tỷ lệ thuế không hợp lệ!")
                continue

            break

        except ValueError:
            print("Tỷ lệ thuế không hợp lệ!")

    BistroTable.update_vat_rate(new_rate)

    print(f"\n>> Thông báo: Rikkei Bistro cập nhật thuế suất VAT mới ở mức {new_rate * 100:.0f}% thành công!")
    print("Sau khi cập nhật, mọi bàn khi thanh toán sẽ áp dụng VAT mới.")


def checkout_feature(table_records: list):
    print("\n--- THANH TOÁN HÓA ĐƠN ---")

    table_id = input("Nhập mã bàn thanh toán: ").strip()

    if not BistroTable.is_valid_table_id(table_id):
        print("Mã bàn không hợp lệ!")
        return

    table_id = BistroTable.normalize_table_id(table_id)
    table = find_table_by_id(table_records, table_id)

    if table is None:
        print("Không tìm thấy mã bàn trong hệ thống!")
        return

    if table.current_bill == 0:
        print("Lỗi: Bàn này hiện đang trống, không có hóa đơn để thanh toán!")
        return

    bill_before_tax, vat_rate, total_payment = table.checkout()

    print(f"\n--- HÓA ĐƠN THANH TOÁN BÀN {table.table_id} ---")
    print(f"Số tiền món ăn: {bill_before_tax:,.0f}đ")
    print(f"Thuế suất VAT áp dụng: {vat_rate * 100:.0f}%")
    print(f"Tổng tiền cần thanh toán (gồm thuế): {total_payment:,.0f}đ")
    print("-----------------------------------")
    print(f">> Thanh toán thành công! Bàn '{table.table_id}' đã được dọn sạch và chuyển sang trạng thái Đang trống.")


def main():
    table_records = [
        BistroTable("TB01", 4),
        BistroTable("TB02", 2),
        BistroTable("TB03", 8)
    ]

    while True:
        try:
            choice = int(input("""
===== HỆ THỐNG ĐIỀU PHỐI BÀN ĂN - RIKKEI BISTRO =====
1. Hiển thị sơ đồ & Trạng thái bàn ăn
2. Gọi món mới (Tăng tiền hóa đơn)
3. Hủy món / Giảm trừ hóa đơn (Sự cố nhà bếp)
4. Cập nhật thuế suất VAT toàn nhà hàng
5. Thanh toán hóa đơn & Trả bàn trống
6. Thoát chương trình
=====================================================
Chọn chức năng (1-6): """))

            match choice:
                case 1:
                    show_tables(table_records)

                case 2:
                    order_dish_feature(table_records)

                case 3:
                    cancel_dish_feature(table_records)

                case 4:
                    update_vat_rate_feature()

                case 5:
                    checkout_feature(table_records)

                case 6:
                    print("Cảm ơn bạn đã sử dụng hệ thống điều phối bàn ăn Rikkei Bistro!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 6!")

        except ValueError:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 6!")


if __name__ == "__main__":
    main()