import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_labels():
    """Hiển thị tem nhãn bằng format_map và F-String padding."""
    print("\n--- DANH SÁCH TEM NHÃN ---")
    for p in product_list:
        data = p.split('-')
        if len(data) < 4:
            print(f"Bỏ qua sản phẩm {data[0]} do sai cấu trúc dữ liệu")
            continue
            
        d = {"m": data[0], "t": data[1], "g": int(data[2]), "r": data[3]}
        template = "Mã: {m:<10} | Tên: {t:<20} | Giá: {g:,} VND | Rating: {r}*"
        print(template.format_map(d))

def sort_products():
    """Sắp xếp đa tiêu chí bằng lambda với Tuple"""
    def sort_key(p):
        data = p.split('-')
        if len(data) < 4 or not data[2].isdigit(): return (0, 0)
        return (-float(data[3]), int(data[2]))

    product_list.sort(key=sort_key)
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, p in enumerate(product_list, 1):
        print(f"{i}. {p}")

def calculate_total_value():
    """Tính tổng giá trị kho hàng bằng functools.reduce."""
    prices = []
    for p in product_list:
        data = p.split('-')
        if len(data) >= 3 and data[2].isdigit():
            prices.append(int(data[2]))
            
    total = functools.reduce(lambda x, y: x + y, prices)
    print(f"\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")

def main():
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1': display_labels()
        elif choice == '2': sort_products()
        elif choice == '3': calculate_total_value()
        elif choice == '4':
            print("Đóng hệ thống...")
            break
        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()