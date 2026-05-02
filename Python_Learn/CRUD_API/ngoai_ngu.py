
from db import get_connection

def get_all():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM NgoaiNgu")

    columns = [col[0] for col in cursor.description]
    data = [dict(zip(columns, row)) for row in cursor.fetchall()]

    conn.close()
    return data


def insert(ma, ten, user, time):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO NgoaiNgu (MaNgoaiNgu, TenNgoaiNgu, NguoiSua, ThoiDiemSua)
        VALUES (?, ?, ?, ?)
    """, (ma, ten, user, time))

    conn.commit()
    conn.close()


def update(ma, ten, user, time):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE NgoaiNgu
        SET TenNgoaiNgu=?, NguoiSua=?, ThoiDiemSua=?
        WHERE MaNgoaiNgu=?
    """, (ten, user, time, ma))

    conn.commit()
    conn.close()


def delete(ma):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM NgoaiNgu WHERE MaNgoaiNgu=?", (ma,))
    conn.commit()
    conn.close()