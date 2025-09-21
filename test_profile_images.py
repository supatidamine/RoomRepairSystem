#!/usr/bin/env python3
"""
สคริปต์ทดสอบการแสดงรูปโปรไฟล์
"""

import requests
import os

def test_profile_images():
    """ทดสอบการแสดงรูปโปรไฟล์"""
    base_url = "http://localhost:5000"
    
    print("🖼️ ทดสอบการแสดงรูปโปรไฟล์")
    print("=" * 50)
    
    # ตรวจสอบไฟล์รูปโปรไฟล์
    profile_images = [
        "admin_profile.jpg",
        "tech_profile.jpg", 
        "user_profile.jpg"
    ]
    
    print("📁 ตรวจสอบไฟล์รูปโปรไฟล์:")
    for image in profile_images:
        image_path = f"static/uploads/{image}"
        if os.path.exists(image_path):
            print(f"✅ {image} - พบไฟล์")
        else:
            print(f"❌ {image} - ไม่พบไฟล์")
    
    # ทดสอบการเข้าถึงรูปภาพผ่าน HTTP
    print("\n🌐 ทดสอบการเข้าถึงรูปภาพผ่าน HTTP:")
    for image in profile_images:
        try:
            response = requests.get(f"{base_url}/static/uploads/{image}")
            if response.status_code == 200:
                print(f"✅ {image} - เข้าถึงได้")
            else:
                print(f"❌ {image} - เข้าถึงไม่ได้ (Status: {response.status_code})")
        except Exception as e:
            print(f"❌ {image} - เกิดข้อผิดพลาด: {e}")
    
    # ทดสอบการ login และดูรูปโปรไฟล์ในหน้าเว็บ
    print("\n🔍 ทดสอบการแสดงรูปโปรไฟล์ในหน้าเว็บ:")
    
    test_accounts = [
        {
            "email": "admin@example.com",
            "password": "admin123",
            "type": "admin",
            "expected_image": "admin_profile.jpg"
        },
        {
            "email": "tech@example.com",
            "password": "tech123", 
            "type": "technician",
            "expected_image": "tech_profile.jpg"
        },
        {
            "email": "user@example.com",
            "password": "user123",
            "type": "user", 
            "expected_image": "user_profile.jpg"
        }
    ]
    
    for account in test_accounts:
        print(f"\n👤 ทดสอบ {account['type']}: {account['email']}")
        
        try:
            session = requests.Session()
            
            # Login
            login_data = {
                "email": account["email"],
                "password": account["password"]
            }
            
            login_response = session.post(f"{base_url}/login", data=login_data, allow_redirects=True)
            
            if login_response.status_code == 200:
                print(f"✅ Login สำเร็จ")
                
                # ตรวจสอบว่ามีรูปโปรไฟล์ในหน้าเว็บหรือไม่
                if account['expected_image'] in login_response.text:
                    print(f"✅ พบรูปโปรไฟล์ {account['expected_image']} ในหน้าเว็บ")
                else:
                    print(f"❌ ไม่พบรูปโปรไฟล์ {account['expected_image']} ในหน้าเว็บ")
                    
            else:
                print(f"❌ Login ล้มเหลว - Status: {login_response.status_code}")
                
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    test_profile_images()
