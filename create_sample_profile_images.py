#!/usr/bin/env python3
"""
สคริปต์สร้างรูปโปรไฟล์ตัวอย่าง
"""

import os
from PIL import Image, ImageDraw, ImageFont
import pymysql

def create_sample_profile_images():
    """สร้างรูปโปรไฟล์ตัวอย่าง"""
    
    # สร้างโฟลเดอร์ uploads ถ้ายังไม่มี
    os.makedirs('static/uploads', exist_ok=True)
    
    # สร้างรูปโปรไฟล์ตัวอย่าง
    profiles = [
        {
            'filename': 'admin_profile.jpg',
            'name': 'Admin',
            'color': (52, 144, 220),  # สีน้ำเงิน
            'icon': '👤'
        },
        {
            'filename': 'tech_profile.jpg', 
            'name': 'Tech',
            'color': (40, 167, 69),   # สีเขียว
            'icon': '🔧'
        },
        {
            'filename': 'user_profile.jpg',
            'name': 'User', 
            'color': (255, 193, 7),  # สีเหลือง
            'icon': '👥'
        }
    ]
    
    for profile in profiles:
        # สร้างรูปภาพ 200x200
        img = Image.new('RGB', (200, 200), profile['color'])
        draw = ImageDraw.Draw(img)
        
        # วาดวงกลมขอบ
        draw.ellipse([10, 10, 190, 190], outline='white', width=3)
        
        # เพิ่มข้อความ
        try:
            # ลองใช้ฟอนต์ระบบ
            font = ImageFont.truetype("arial.ttf", 60)
        except:
            # ถ้าไม่มีฟอนต์ ใช้ฟอนต์ default
            font = ImageFont.load_default()
        
        # วาดข้อความตรงกลาง
        text = profile['icon']
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        x = (200 - text_width) // 2
        y = (200 - text_height) // 2
        
        draw.text((x, y), text, fill='white', font=font)
        
        # บันทึกรูปภาพ
        img.save(f'static/uploads/{profile["filename"]}')
        print(f"✅ สร้างรูปโปรไฟล์: {profile['filename']}")
    
    print("\n🎨 สร้างรูปโปรไฟล์ตัวอย่างเสร็จสิ้น!")

def update_database_with_profile_images():
    """อัปเดตฐานข้อมูลด้วยรูปโปรไฟล์ตัวอย่าง"""
    try:
        connection = pymysql.connect(
            host='localhost',
            user='root',
            password='',
            database='room_repair_system',
            charset='utf8mb4'
        )
        
        cursor = connection.cursor()
        
        # อัปเดตรูปโปรไฟล์
        updates = [
            ("admin@example.com", "admin_profile.jpg"),
            ("tech@example.com", "tech_profile.jpg"),
            ("user@example.com", "user_profile.jpg")
        ]
        
        for email, filename in updates:
            cursor.execute(
                "UPDATE users SET profile_image = %s WHERE email = %s",
                (filename, email)
            )
            print(f"✅ อัปเดตรูปโปรไฟล์: {email} -> {filename}")
        
        connection.commit()
        cursor.close()
        connection.close()
        
        print("\n📊 อัปเดตฐานข้อมูลเสร็จสิ้น!")
        
    except pymysql.Error as e:
        print(f"❌ ไม่สามารถอัปเดตฐานข้อมูลได้: {e}")

if __name__ == "__main__":
    print("🎨 สร้างรูปโปรไฟล์ตัวอย่าง")
    print("=" * 40)
    
    create_sample_profile_images()
    update_database_with_profile_images()
    
    print("\n🚀 เสร็จสิ้น! ตอนนี้ระบบจะแสดงรูปโปรไฟล์แล้ว")
