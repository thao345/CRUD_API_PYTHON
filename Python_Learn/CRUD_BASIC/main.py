from ngoai_ngu_CRUD import *

while True:
    print("\n===== MENU =====")
    print("1. Thêm ngoại ngữ")
    print("2. Xem danh sách")
    print("3. Cập nhật")
    print("4. Xóa")
    print("0. Thoát")

    choice = input("Chọn: ")

    if choice == "1":
        ma = input("Mã: ")
        ten = input("Tên: ")
        user = input("Người sửa: ")
        insert_ngoaingu(ma, ten, user)

    elif choice == "2":
        rows = get_all_ngoaingu()
        for row in rows:
            print("Mã ngoại ngữ: ",row.MaNgoaiNgu, "/", "Tên ngoại ngữ: ",row.TenNgoaiNgu)

    elif choice == "3":
        ma = input("Mã cần sửa: ")
        ten = input("Tên mới: ")
        user = input("Người sửa: ")
        update_ngoaingu(ma, ten, user)

    elif choice == "4":
        ma = input("Mã cần xóa: ")
        delete_ngoaingu(ma)

    elif choice == "0":
        break

    else:
        print("❌ Lựa chọn không hợp lệ")