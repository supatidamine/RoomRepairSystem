#!/usr/bin/env python3
"""
สคริปต์ทดสอบการ login ช่างซ่อม
"""

import requests

def test_technician_login():
    """ทดสอบการ login ช่างซ่อม"""
    base_url = "http://localhost:5000"
    
    print("🔍 ทดสอบการ login ช่างซ่อม")
    print("=" * 40)
    
    try:
        # สร้าง session
        session = requests.Session()
        
        # เข้าสู่ระบบ
        login_data = {
            "email": "tech@example.com",
            "password": "tech123"
        }
        
        print("📡 กำลัง login...")
        login_response = session.post(f"{base_url}/login", data=login_data, allow_redirects=False)
        
        print(f"Login Status: {login_response.status_code}")
        if login_response.status_code == 302:
            redirect_url = login_response.headers.get('Location', '')
            print(f"Redirect ไป: {redirect_url}")
            
            # ทดสอบเข้าถึง dashboard
            print("📡 กำลังเข้าถึง technician dashboard...")
            dashboard_response = session.get(f"{base_url}/technician/dashboard")
            print(f"Dashboard Status: {dashboard_response.status_code}")
            
            if dashboard_response.status_code == 200:
                print("✅ เข้าถึง technician dashboard สำเร็จ!")
            else:
                print(f"❌ เข้าถึง technician dashboard ล้มเหลว")
                print(f"Response content: {dashboard_response.text[:500]}")
        else:
            print(f"❌ Login ล้มเหลว")
            print(f"Response content: {login_response.text[:500]}")
            
    except requests.exceptions.ConnectionError:
        print("❌ ไม่สามารถเชื่อมต่อกับเซิร์ฟเวอร์ได้")
        print("💡 ตรวจสอบว่า Flask app ทำงานอยู่ที่ http://localhost:5000")
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    test_technician_login()
