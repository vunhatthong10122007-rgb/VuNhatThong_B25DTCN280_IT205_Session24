class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_vailable = True

    @property
    def price(self):
        return self.__price
    
    def menu_status(self):
        if self.is_vailable:
            return"Dang ban"
        return"Ngung ban"
    
    def toggle_available(self):
        self.is_vailable = not self.is_vailable

from tabulate import tabulate
def display_menu(menu):
    print("----- DANH SACH DO UONG -----")
    # tạo 1 nơi để lưu trữ dữ liệu của menu trong bài này 
    drink_data = []
    # duyêt qua để lấy được các dữ liệu 
    for drink in menu:
        # append các dữ liệu 
        drink_data.append([drink.code, drink.name, drink.price, drink.menu_status()])

    # tạo bảng 
    table = tabulate(
        drink_data,
        headers = ["Mã món", "Tên món", "Giá bán", "Trạng thái"],
        tablefmt = "grid"
    )
    print(table)


def add_drink(menu):
    while True:
        inp_code = input("Nhập mã món: ").strip()
        if inp_code == "":
            print("Không được để trống")
            continue
        found = False
        for drink in menu:
            if drink.code == inp_code:
                print("Mã món đã tồn tại trong hệ thống!")
                continue
        if not found:
            inp_name = input("Nhập tên món: ")
            inp_price = float(input("Nhập giá món: "))
            if inp_price <=0:   
                print("Giá bán không hợp lệ!")
                continue
            else:   
                new_drink = Drink(inp_code, inp_name, inp_price)
                menu.append(new_drink)
                print(f"Thành công: Đã thêm món {inp_name} vào thực đơn!")
                break
                

def update_available(menu):
    while True:
        inp_code_update = input("Nhập mã món cần cập nhật: ").strip()
        if inp_code_update == "":
            print("Không được để trống!")
            continue

        found_drink = None
        for drink in menu:
            if drink.code == inp_code_update:
                found_drink = drink
                break  
        
        if found_drink:
            found_drink.toggle_available()
            print(f"Đã cập nhật trạng thái món {found_drink.code}.")
            print(f"Trạng thái hiện tại: {found_drink.menu_status()}")
            break  
        else:
            print("Không tìm thấy món có mã này!")
            break  
        

def main():
    menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
    ]

    while True:
        choice = input("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
Chọn chức năng (1-4):
""")
        match choice:
            case "1":
                display_menu(menu)
            case "2":
                add_drink(menu)
            case "3":
                update_available(menu)
            case "4":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break
            case _:
                print("Loi! Vui long nhap dung 1-4.")

if __name__ == "__main__":
    main()