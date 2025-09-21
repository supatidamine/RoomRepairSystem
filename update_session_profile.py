#!/usr/bin/env python3
"""
สคริปต์อัปเดต session profile
"""

import pymysql

def update_session_profile():
    """อัปเดต session profile"""
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',
            database='room_repair_system',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # ตรวจสอบข้อมูลผู้ใช้
        print("👥 ข้อมูลผู้ใช้ในฐานข้อมูล:")
        cursor.execute("SELECT id, email, full_name, profile_image FROM users")
        users = cursor.fetchall()
        
        for user in users:
            print(f"   ID: {user[0]}, Email: {user[1]}, Name: {user[2]}, Profile: {user[3]}")
        
        cursor.close()
        connection.close()
        
        print("\n💡 วิธีแก้ไข:")
        print("1. ออกจากระบบและเข้าสู่ระบบใหม่")
        print("2. หรือรีเฟรชหน้าเว็บ")
        print("3. หรือรอให้ session หมดอายุ")
        
        return True
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถเชื่อมต่อได้: {e}")
        return False

if __name__ == "__main__":
    print("🔄 อัปเดต session profile")
    print("=" * 40)
    update_session_profile()
