#!/usr/bin/env python3
"""
สคริปต์สร้างข้อมูลผู้ใช้ทดสอบ
"""

import pymysql
from werkzeug.security import generate_password_hash

def create_test_users():
    """สร้างข้อมูลผู้ใช้ทดสอบ"""
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ
            database='room_repair_system',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # ลบข้อมูลเก่า (ถ้ามี)
        cursor.execute("DELETE FROM technicians")
        cursor.execute("DELETE FROM users")
        
        # สร้างข้อมูลแอดมิน
        admin_password = generate_password_hash('admin123')
        admin_sql = """
        INSERT INTO users (email, password_hash, user_type, full_name, phone, line_id, room_number, created_at)
        VALUES ('admin@example.com', %s, 'admin', 'ผู้ดูแลระบบ', '0812345678', 'admin_line', 'ADMIN', NOW())
        """
        cursor.execute(admin_sql, (admin_password,))
        admin_id = cursor.lastrowid
        
        # สร้างข้อมูลช่างซ่อม
        tech_password = generate_password_hash('tech123')
        tech_sql = """
        INSERT INTO users (email, password_hash, user_type, full_name, phone, line_id, room_number, created_at)
        VALUES ('tech@example.com', %s, 'technician', 'สมชาย ใจดี', '0811111111', 'tech_line', 'TECH', NOW())
        """
        cursor.execute(tech_sql, (tech_password,))
        tech_user_id = cursor.lastrowid
        
        # สร้างข้อมูลช่างซ่อมในตาราง technicians
        technician_sql = """
        INSERT INTO technicians (user_id, employee_id, specialization, status, created_at)
        VALUES (%s, 'TECH001', 'ไฟฟ้า', 'active', NOW())
        """
        cursor.execute(technician_sql, (tech_user_id,))
        
        # สร้างข้อมูลผู้ใช้ทั่วไป
        user_password = generate_password_hash('user123')
        user_sql = """
        INSERT INTO users (email, password_hash, user_type, full_name, phone, line_id, room_number, created_at)
        VALUES ('user@example.com', %s, 'user', 'สมหมาย ดีใจ', '0844444444', 'user_line', '101', NOW())
        """
        cursor.execute(user_sql, (user_password,))
        
        connection.commit()
        print("✅ สร้างข้อมูลผู้ใช้ทดสอบสำเร็จ!")
        print("\n📊 ข้อมูลทดสอบที่สร้าง:")
        print("   👤 แอดมิน: admin@example.com / admin123")
        print("   🔧 ช่างซ่อม: tech@example.com / tech123")
        print("   👥 ผู้ใช้: user@example.com / user123")
        
        cursor.close()
        connection.close()
        
        return True
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถสร้างข้อมูลได้: {e}")
        return False

if __name__ == "__main__":
    print("🚀 สร้างข้อมูลผู้ใช้ทดสอบ")
    print("=" * 40)
    create_test_users()
