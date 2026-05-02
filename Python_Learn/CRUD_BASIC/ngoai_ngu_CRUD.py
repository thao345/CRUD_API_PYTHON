from db import get_connection

# CREATE
def insert_ngoaingu(ma, ten, user):
    conn = get_connection()  #Gọi hàm kết nối tới Microsoft SQL Server
    cursor = conn.cursor() # cursor là “con trỏ” để: gửi lệnh SQL và nhận dữ liệu

    cursor.execute("""
        INSERT INTO NgoaiNgu (MaNgoaiNgu, TenNgoaiNgu, NguoiSua, ThoiDiemSua)
        VALUES (?, ?, ?, GETDATE())
    """, (ma, ten, user))

    conn.commit() # cần commite sau khi insert, update, delete
    conn.close()
    print("✅ Insert thành công")


# READ
def get_all_ngoaingu():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM NgoaiNgu")
    rows = cursor.fetchall() # Lấy toàn bộ dữ liệu trong bảng

    conn.close()
    return rows


# UPDATE
def update_ngoaingu(ma, ten_moi, user):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE NgoaiNgu
        SET TenNgoaiNgu = ?, NguoiSua = ?, ThoiDiemSua = GETDATE()
        WHERE MaNgoaiNgu = ?
    """, (ten_moi, user, ma))

    conn.commit()
    conn.close()
    print("✅ Update thành công")


# DELETE
def delete_ngoaingu(ma):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM NgoaiNgu
        WHERE MaNgoaiNgu = ?
    """, (ma,))

    conn.commit()
    conn.close()
    print("✅ Delete thành công")