#!/usr/bin/env python3
"""
สคริปต์ตรวจสอบข้อมูลผู้ใช้ในฐานข้อมูล
"""

import pymysql

def check_users():
    """ตรวจสอบข้อมูลผู้ใช้ในฐานข้อมูล"""
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ
            database='room_repair_system',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # ตรวจสอบข้อมูลในตาราง users
        print("👥 ข้อมูลผู้ใช้ในระบบ:")
        cursor.execute("SELECT id, email, password_hash, user_type, full_name FROM users")
        users = cursor.fetchall()
        
        for user in users:
            print(f"   ID: {user[0]}, Email: {user[1]}, Type: {user[3]}, Name: {user[4]}")
        
        # ตรวจสอบข้อมูลในตาราง technicians
        print("\n🔧 ข้อมูลช่างซ่อมในระบบ:")
        cursor.execute("SELECT id, user_id, employee_id, specialization FROM technicians")
        technicians = cursor.fetchall()
        
        for tech in technicians:
            print(f"   ID: {tech[0]}, User ID: {tech[1]}, Employee ID: {tech[2]}, Specialization: {tech[3]}")
        
        cursor.close()
        connection.close()
        
        return True
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถเชื่อมต่อได้: {e}")
        return False

if __name__ == "__main__":
    print("🔍 ตรวจสอบข้อมูลผู้ใช้ในฐานข้อมูล")
    print("=" * 50)
    check_users()
