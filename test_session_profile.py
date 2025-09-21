#!/usr/bin/env python3
"""
สคริปต์ทดสอบ session และรูปโปรไฟล์
"""

import requests

def test_session_profile():
    """ทดสอบ session และรูปโปรไฟล์"""
    base_url = "http://localhost:5000"
    
    print("🔍 ทดสอบ session และรูปโปรไฟล์")
    print("=" * 50)
    
    test_accounts = [
        {
            "email": "admin@example.com",
            "password": "admin123",
            "type": "admin"
        },
        {
            "email": "tech@example.com",
            "password": "tech123", 
            "type": "technician"
        },
        {
            "email": "user@example.com",
            "password": "user123",
            "type": "user"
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
                if 'profile_image' in login_response.text:
                    print(f"✅ พบ profile_image ในหน้าเว็บ")
                else:
                    print(f"❌ ไม่พบ profile_image ในหน้าเว็บ")
                
                # ตรวจสอบว่ามีรูปโปรไฟล์ในหน้าเว็บหรือไม่
                if 'uploads/' in login_response.text:
                    print(f"✅ พบ uploads/ ในหน้าเว็บ")
                else:
                    print(f"❌ ไม่พบ uploads/ ในหน้าเว็บ")
                    
                # ตรวจสอบว่ามี session.user_profile_image หรือไม่
                if 'session.user_profile_image' in login_response.text:
                    print(f"✅ พบ session.user_profile_image ในหน้าเว็บ")
                else:
                    print(f"❌ ไม่พบ session.user_profile_image ในหน้าเว็บ")
                    
            else:
                print(f"❌ Login ล้มเหลว - Status: {login_response.status_code}")
                
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    test_session_profile()
