import datetime

class MenuItem:
    """Đại diện cho một món ăn trong menu."""
    def __init__(self, item_id, name, price):
        self.item_id = item_id
        self.name = name
        self.price = price

class Menu:
    """Quản lý danh sách các món ăn."""
    def __init__(self):
        self.items = {
            "1": MenuItem("1", "Phở Bò", 50000),
            "2": MenuItem("2", "Bún Chả", 45000),
            "3": MenuItem("3", "Cơm Tấm", 55000),
            "4": MenuItem("4", "Trà Đá", 5000),
            "5": MenuItem("5", "Cà Phê Sữa", 25000)
        }

    def display_menu(self):
        print("\n" + "-"*35)
        print(f"{'MENU QUÁN ĂN':^35}")
        print("-" * 35)
        print(f"{'ID':<5} | {'Tên món':<15} | {'Giá (VND)':>10}")
        print("-" * 35)
        for item_id, item in self.items.items():
            print(f"{item_id:<5} | {item.name:<15} | {item.price:>10,.0f}")
        print("-" * 35)

    def get_item(self, item_id):
        return self.items.get(item_id)

class Order:
    """Quản lý đơn hàng và tính toán hóa đơn."""
    def __init__(self):
        self.ordered_items = []
        self.tax_rate = 0.08  # Thuế VAT 8%

    def add_item(self, menu_item, quantity):
        self.ordered_items.append({"item": menu_item, "quantity": quantity})
        print(f"Đã thêm {quantity} x {menu_item.name} vào hóa đơn.")

    def calculate_total(self):
        subtotal = sum(order["item"].price * order["quantity"] for order in self.ordered_items)
        tax = subtotal * self.tax_rate
        total = subtotal + tax
        return subtotal, tax, total

    def print_receipt(self):
        if not self.ordered_items:
            print("\nChưa có món nào được gọi!")
            return

        print("\n" + "="*40)
        print(f"{'HÓA ĐƠN THANH TOÁN':^40}")
        print(f"Ngày: {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        print("="*40)
        
        for order in self.ordered_items:
            item = order["item"]
            qty = order["quantity"]
            total_price = item.price * qty
            print(f"{item.name:<18} x{qty:<4} {total_price:>13,.0f} VND")
        
        print("-" * 40)
        subtotal, tax, total = self.calculate_total()
        print(f"Tạm tính: {subtotal:>25,.0f} VND")
        print(f"Thuế VAT (8%): {tax:>20,.0f} VND")
        print(f"TỔNG CỘNG: {total:>24,.0f} VND")
        print("="*40)
        print(f"{'Cảm ơn và hẹn gặp lại!':^40}\n")

def main():
    menu = Menu()
    order = Order()

    while True:
        menu.display_menu()
        print("\nCÁC TÙY CHỌN:")
        print("1. Gọi món (Nhập ID)")
        print("2. In hóa đơn và Thoát")
        
        choice = input("Vui lòng chọn (1/2 hoặc ID món): ").strip()
        
        if choice == '2':
            order.print_receipt()
            break
        else:
            # Nếu người dùng nhập trực tiếp ID món thay vì bấm phím 1
            item_id = choice if choice != '1' else input("Nhập ID món ăn muốn gọi: ").strip()
            
            selected_item = menu.get_item(item_id)
            if selected_item:
                try:
                    quantity = int(input(f"Nhập số lượng cho {selected_item.name}: "))
                    if quantity > 0:
                        order.add_item(selected_item, quantity)
                    else:
                        print("Số lượng phải lớn hơn 0.")
                except ValueError:
                    print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")
            else:
                print("Lỗi: ID món ăn không tồn tại. Vui lòng thử
