# Câu 1
Unit_price = int(input('Vui lòng nhập đơn giá sản phẩm: '))
quantity = int(input('Số lượng mua sản phẩm: '))

print('Đơn giá sản phẩm: ',Unit_price, "VND")
print('Số lượng mua: ', quantity)

sum = Unit_price * quantity

print('Tổng tiền phải trả là: ', sum, "VND")

if sum >= 1000000:
    print('Bạn được giảm giá 10%')
    discount = sum * 0.1
    print('Số tiền được giảm là: ', discount, "VND")
    final_price = sum - discount
    print('Số tiền phải trả sau khi giảm giá là: ', final_price, "VND")
else:
    print('Bạn không được giảm giá')
    print('Số tiền phải trả là: ', sum, "VND")

    print("--"*40)

# Câu 2
print("\n Vui lòng nhập mật khẩu để đăng nhập: ")
mat_khau_dung = "123456"
so_lan_nhap = 0

while so_lan_nhap < 3:
    mat_khau_nhap = input("Nhập mật khẩu: ").strip()
    so_lan_nhap += 1
    if mat_khau_nhap == mat_khau_dung:
        print("Đăng nhập thành công!")
        break
    else:
        print("Mật khẩu sai, vui lòng nhập lại!")
        if so_lan_nhap == 3:
            print("Tài khoản đã bị khóa!")
            break
