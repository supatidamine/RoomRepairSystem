#!/usr/bin/env python3
"""
สคริปต์ทดสอบการ logout และ login ใหม่
"""

import requests

def test_logout_login():
    """ทดสอบการ logout และ login ใหม่"""
    base_url = "http://localhost:5000"
    
    print("🔄 ทดสอบการ logout และ login ใหม่")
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
            
            print("📡 กำลัง login...")
            login_response = session.post(f"{base_url}/login", data=login_data, allow_redirects=True)
            
            if login_response.status_code == 200:
                print(f"✅ Login สำเร็จ")
                
                # ตรวจสอบว่ามีรูปโปรไฟล์ในหน้าเว็บหรือไม่
                if 'uploads/' in login_response.text:
                    print(f"✅ พบรูปโปรไฟล์ในหน้าเว็บ")
                else:
                    print(f"❌ ไม่พบรูปโปรไฟล์ในหน้าเว็บ")
                
                # Logout
                print("📡 กำลัง logout...")
                logout_response = session.get(f"{base_url}/logout", allow_redirects=True)
                
                if logout_response.status_code == 200:
                    print(f"✅ Logout สำเร็จ")
                    
                    # Login ใหม่
                    print("📡 กำลัง login ใหม่...")
                    login_response2 = session.post(f"{base_url}/login", data=login_data, allow_redirects=True)
                    
                    if login_response2.status_code == 200:
                        print(f"✅ Login ใหม่สำเร็จ")
                        
                        # ตรวจสอบว่ามีรูปโปรไฟล์ในหน้าเว็บหรือไม่
                        if 'uploads/' in login_response2.text:
                            print(f"✅ พบรูปโปรไฟล์ในหน้าเว็บหลัง login ใหม่")
                        else:
                            print(f"❌ ไม่พบรูปโปรไฟล์ในหน้าเว็บหลัง login ใหม่")
                    else:
                        print(f"❌ Login ใหม่ล้มเหลว - Status: {login_response2.status_code}")
                else:
                    print(f"❌ Logout ล้มเหลว - Status: {logout_response.status_code}")
                    
            else:
                print(f"❌ Login ล้มเหลว - Status: {login_response.status_code}")
                
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    test_logout_login()
