#!/usr/bin/env python3
"""
สคริปต์ทดสอบการ login
"""

import pymysql
from werkzeug.security import check_password_hash

def test_login():
    """ทดสอบการ login"""
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ
            database='room_repair_system',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # ทดสอบ login แอดมิน
        print("🔍 ทดสอบการ login:")
        
        # แอดมิน
        cursor.execute("SELECT id, email, password_hash, user_type, full_name FROM users WHERE email = 'admin@example.com'")
        admin = cursor.fetchone()
        
        if admin:
            print(f"✅ พบแอดมิน: {admin[1]} (Type: {admin[3]})")
            # ทดสอบรหัสผ่าน
            if check_password_hash(admin[2], 'admin123'):
                print("✅ รหัสผ่านแอดมินถูกต้อง")
            else:
                print("❌ รหัสผ่านแอดมินไม่ถูกต้อง")
        else:
            print("❌ ไม่พบแอดมิน")
        
        # ช่างซ่อม
        cursor.execute("SELECT id, email, password_hash, user_type, full_name FROM users WHERE email = 'tech@example.com'")
        tech = cursor.fetchone()
        
        if tech:
            print(f"✅ พบช่างซ่อม: {tech[1]} (Type: {tech[3]})")
            # ทดสอบรหัสผ่าน
            if check_password_hash(tech[2], 'tech123'):
                print("✅ รหัสผ่านช่างซ่อมถูกต้อง")
            else:
                print("❌ รหัสผ่านช่างซ่อมไม่ถูกต้อง")
        else:
            print("❌ ไม่พบช่างซ่อม")
        
        # ผู้ใช้ทั่วไป
        cursor.execute("SELECT id, email, password_hash, user_type, full_name FROM users WHERE email = 'user@example.com'")
        user = cursor.fetchone()
        
        if user:
            print(f"✅ พบผู้ใช้: {user[1]} (Type: {user[3]})")
            # ทดสอบรหัสผ่าน
            if check_password_hash(user[2], 'user123'):
                print("✅ รหัสผ่านผู้ใช้ถูกต้อง")
            else:
                print("❌ รหัสผ่านผู้ใช้ไม่ถูกต้อง")
        else:
            print("❌ ไม่พบผู้ใช้")
        
        cursor.close()
        connection.close()
        
        return True
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถเชื่อมต่อได้: {e}")
        return False

if __name__ == "__main__":
    print("🚀 ทดสอบการ login")
    print("=" * 30)
    test_login()
