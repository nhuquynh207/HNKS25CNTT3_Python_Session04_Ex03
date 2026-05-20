max_value = None
min_value = None
quantity = int(input("Nhập số lượng hóa đơn trong ca :"))
for i in range(1,quantity+1):
    value = int(input(f"Nhập giá trị hóa đơn thứ {i}:"))
    
    if min_value is None and max_value is None:
        min_value = value
        max_value = value
    else:
        if max_value < value:
            max_value = value
        if min_value > value:
            min_value = value

print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print(f"Hóa đơn có giá trị cao nhất: {max_value} VNĐ")
print(f"Hóa đơn có giá trị thấp nhất: {min_value} VNĐ")