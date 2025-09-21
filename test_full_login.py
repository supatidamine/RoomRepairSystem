#!/usr/bin/env python3
"""
สคริปต์ทดสอบการ login แบบเต็มรูปแบบ
"""

import requests
import json

def test_login():
    """ทดสอบการ login ผ่าน HTTP"""
    base_url = "http://localhost:5000"
    
    # ข้อมูลทดสอบ
    test_accounts = [
        {
            "email": "admin@example.com",
            "password": "admin123",
            "type": "admin",
            "expected_redirect": "/admin/dashboard"
        },
        {
            "email": "tech@example.com", 
            "password": "tech123",
            "type": "technician",
            "expected_redirect": "/technician/dashboard"
        },
        {
            "email": "user@example.com",
            "password": "user123", 
            "type": "user",
            "expected_redirect": "/user/dashboard"
        }
    ]
    
    print("🚀 ทดสอบการ login ผ่าน HTTP")
    print("=" * 50)
    
    for account in test_accounts:
        print(f"\n🔍 ทดสอบ {account['type']}: {account['email']}")
        
        try:
            # สร้าง session
            session = requests.Session()
            
            # เข้าสู่ระบบ
            login_data = {
                "email": account["email"],
                "password": account["password"]
            }
            
            response = session.post(f"{base_url}/login", data=login_data, allow_redirects=False)
            
            if response.status_code == 302:  # Redirect
                redirect_url = response.headers.get('Location', '')
                print(f"✅ Login สำเร็จ - Redirect ไป: {redirect_url}")
                
                # ตรวจสอบ dashboard
                if account["expected_redirect"] in redirect_url:
                    print(f"✅ Redirect ถูกต้อง")
                else:
                    print(f"❌ Redirect ไม่ถูกต้อง - คาดหวัง: {account['expected_redirect']}")
                    
            else:
                print(f"❌ Login ล้มเหลว - Status: {response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("❌ ไม่สามารถเชื่อมต่อกับเซิร์ฟเวอร์ได้")
            print("💡 ตรวจสอบว่า Flask app ทำงานอยู่ที่ http://localhost:5000")
            break
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    test_login()
