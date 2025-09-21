#!/usr/bin/env python3
"""
สคริปต์สำหรับตั้งค่าและเชื่อมต่อฐานข้อมูล MySQL
สำหรับระบบแจ้งซ่อมห้องพัก
"""

import pymysql
import os
import sys
from config import Config

def test_mysql_connection():
    """ทดสอบการเชื่อมต่อ MySQL"""
    try:
        # ลองเชื่อมต่อโดยไม่ระบุฐานข้อมูลก่อน
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ
            charset='utf8mb4'
        )
        
        print("✅ เชื่อมต่อ MySQL Server สำเร็จ!")
        return connection
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถเชื่อมต่อ MySQL ได้: {e}")
        print("\n📋 วิธีแก้ไข:")
        print("1. ตรวจสอบว่า MySQL Server ทำงานอยู่")
        print("2. ตรวจสอบ username และ password")
        print("3. ติดตั้ง MySQL Server หากยังไม่ได้ติดตั้ง")
        return None

def create_database(connection):
    """สร้างฐานข้อมูล"""
    try:
        cursor = connection.cursor()
        
        # สร้างฐานข้อมูล
        cursor.execute("CREATE DATABASE IF NOT EXISTS room_repair_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci")
        print("✅ สร้างฐานข้อมูล room_repair_system สำเร็จ!")
        
        # เลือกฐานข้อมูล
        cursor.execute("USE room_repair_system")
        print("✅ เลือกฐานข้อมูล room_repair_system สำเร็จ!")
        
        return True
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถสร้างฐานข้อมูลได้: {e}")
        return False

def import_database_schema():
    """Import โครงสร้างฐานข้อมูลจากไฟล์ SQL"""
    try:
        # อ่านไฟล์ database_schema.sql
        with open('database_schema.sql', 'r', encoding='utf-8') as file:
            sql_script = file.read()
        
        # แยกคำสั่ง SQL
        sql_commands = [cmd.strip() for cmd in sql_script.split(';') if cmd.strip()]
        
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ
            database='room_repair_system',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        for command in sql_commands:
            if command:
                cursor.execute(command)
        
        connection.commit()
        print("✅ Import โครงสร้างฐานข้อมูลสำเร็จ!")
        
        cursor.close()
        connection.close()
        return True
        
    except FileNotFoundError:
        print("❌ ไม่พบไฟล์ database_schema.sql")
        return False
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถ import โครงสร้างฐานข้อมูลได้: {e}")
        return False

def create_test_data():
    """สร้างข้อมูลทดสอบ"""
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ
            database='room_repair_system',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # สร้างข้อมูลแอดมิน
        admin_sql = """
        INSERT IGNORE INTO users (username, email, password_hash, role, full_name, phone, line_id, room_number, created_at)
        VALUES ('admin', 'admin@example.com', 'admin123', 'admin', 'ผู้ดูแลระบบ', '0812345678', 'admin_line', 'ADMIN', NOW())
        """
        cursor.execute(admin_sql)
        
        # สร้างข้อมูลช่างซ่อม
        technician_sql = """
        INSERT IGNORE INTO technicians (technician_id, full_name, email, phone, specialization, status, created_at)
        VALUES 
        ('TECH001', 'สมชาย ใจดี', 'somchai@example.com', '0811111111', 'ไฟฟ้า', 'active', NOW()),
        ('TECH002', 'สมหญิง เก่ง', 'somying@example.com', '0822222222', 'ประปา', 'active', NOW()),
        ('TECH003', 'สมศักดิ์ เร็ว', 'somsak@example.com', '0833333333', 'แอร์', 'active', NOW())
        """
        cursor.execute(technician_sql)
        
        # สร้างข้อมูลผู้ใช้ทดสอบ
        user_sql = """
        INSERT IGNORE INTO users (username, email, password_hash, role, full_name, phone, line_id, room_number, created_at)
        VALUES 
        ('user001', 'user001@example.com', 'user123', 'user', 'สมหมาย ดีใจ', '0844444444', 'user001_line', '101', NOW()),
        ('user002', 'user002@example.com', 'user123', 'user', 'สมศรี ร่าเริง', '0855555555', 'user002_line', '102', NOW())
        """
        cursor.execute(user_sql)
        
        connection.commit()
        print("✅ สร้างข้อมูลทดสอบสำเร็จ!")
        
        cursor.close()
        connection.close()
        return True
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถสร้างข้อมูลทดสอบได้: {e}")
        return False

def main():
    """ฟังก์ชันหลัก"""
    print("🚀 เริ่มตั้งค่าฐานข้อมูล MySQL สำหรับระบบแจ้งซ่อมห้องพัก")
    print("=" * 60)
    
    # ขั้นตอนที่ 1: ทดสอบการเชื่อมต่อ
    print("\n📡 ขั้นตอนที่ 1: ทดสอบการเชื่อมต่อ MySQL")
    connection = test_mysql_connection()
    
    if not connection:
        print("\n❌ ไม่สามารถดำเนินการต่อได้ กรุณาแก้ไขปัญหา MySQL ก่อน")
        return
    
    # ขั้นตอนที่ 2: สร้างฐานข้อมูล
    print("\n🗄️ ขั้นตอนที่ 2: สร้างฐานข้อมูล")
    if create_database(connection):
        connection.close()
        
        # ขั้นตอนที่ 3: Import โครงสร้างฐานข้อมูล
        print("\n📋 ขั้นตอนที่ 3: Import โครงสร้างฐานข้อมูล")
        if import_database_schema():
            
            # ขั้นตอนที่ 4: สร้างข้อมูลทดสอบ
            print("\n🧪 ขั้นตอนที่ 4: สร้างข้อมูลทดสอบ")
            if create_test_data():
                print("\n🎉 ตั้งค่าฐานข้อมูลเสร็จสมบูรณ์!")
                print("\n📊 ข้อมูลทดสอบที่สร้าง:")
                print("   👤 แอดมิน: admin / admin123")
                print("   🔧 ช่างซ่อม: TECH001, TECH002, TECH003")
                print("   👥 ผู้ใช้: user001, user002 (รหัสผ่าน: user123)")
                print("\n🚀 พร้อมใช้งาน! รันคำสั่ง: python app.py")
            else:
                print("\n❌ ไม่สามารถสร้างข้อมูลทดสอบได้")
        else:
            print("\n❌ ไม่สามารถ import โครงสร้างฐานข้อมูลได้")
    else:
        print("\n❌ ไม่สามารถสร้างฐานข้อมูลได้")

if __name__ == "__main__":
    main()
