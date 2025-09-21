#!/usr/bin/env python3
"""
สคริปต์ทดสอบการเชื่อมต่อฐานข้อมูล MySQL
"""

import pymysql
import sys

def test_connection():
    """ทดสอบการเชื่อมต่อฐานข้อมูล"""
    print("🔍 ทดสอบการเชื่อมต่อฐานข้อมูล MySQL...")
    
    try:
        # ทดสอบเชื่อมต่อ MySQL Server (ไม่ระบุฐานข้อมูล)
        print("📡 กำลังเชื่อมต่อ MySQL Server...")
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ
            charset='utf8mb4'
        )
        
        print("✅ เชื่อมต่อ MySQL Server สำเร็จ!")
        
        # ตรวจสอบฐานข้อมูล
        cursor = connection.cursor()
        cursor.execute("SHOW DATABASES")
        databases = cursor.fetchall()
        
        print(f"📊 พบฐานข้อมูล {len(databases)} ฐาน:")
        for db in databases:
            print(f"   - {db[0]}")
        
        # ตรวจสอบฐานข้อมูล room_repair_system
        if ('room_repair_system',) in databases:
            print("✅ พบฐานข้อมูล room_repair_system!")
            
            # ทดสอบเชื่อมต่อฐานข้อมูล
            cursor.execute("USE room_repair_system")
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            
            print(f"📋 พบตาราง {len(tables)} ตาราง:")
            for table in tables:
                print(f"   - {table[0]}")
                
            # ตรวจสอบข้อมูลในตาราง users
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            print(f"👥 จำนวนผู้ใช้ในระบบ: {user_count} คน")
            
            # ตรวจสอบข้อมูลในตาราง technicians
            cursor.execute("SELECT COUNT(*) FROM technicians")
            tech_count = cursor.fetchone()[0]
            print(f"🔧 จำนวนช่างซ่อมในระบบ: {tech_count} คน")
            
        else:
            print("❌ ไม่พบฐานข้อมูล room_repair_system")
            print("💡 รันคำสั่ง: python setup_mysql.py")
        
        cursor.close()
        connection.close()
        
        return True
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถเชื่อมต่อได้: {e}")
        print("\n🔧 วิธีแก้ไข:")
        print("1. ตรวจสอบว่า MySQL Server ทำงานอยู่")
        print("2. ตรวจสอบ username และ password")
        print("3. ติดตั้ง MySQL Server หากยังไม่ได้ติดตั้ง")
        print("4. อ่านคู่มือ: MYSQL_SETUP_GUIDE.md")
        return False

if __name__ == "__main__":
    print("🚀 ระบบแจ้งซ่อมห้องพัก - ทดสอบการเชื่อมต่อฐานข้อมูล")
    print("=" * 60)
    
    if test_connection():
        print("\n🎉 การเชื่อมต่อฐานข้อมูลสำเร็จ!")
        print("🚀 พร้อมใช้งาน! รันคำสั่ง: python app.py")
    else:
        print("\n❌ การเชื่อมต่อฐานข้อมูลล้มเหลว!")
        print("📖 อ่านคู่มือการติดตั้ง: MYSQL_SETUP_GUIDE.md")
        sys.exit(1)
