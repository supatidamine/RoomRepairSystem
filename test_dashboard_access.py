#!/usr/bin/env python3
"""
สคริปต์ทดสอบการเข้าถึง dashboard
"""

import requests

def test_dashboard_access():
    """ทดสอบการเข้าถึง dashboard"""
    base_url = "http://localhost:5000"
    
    # ข้อมูลทดสอบ
    test_accounts = [
        {
            "email": "admin@example.com",
            "password": "admin123",
            "type": "admin",
            "dashboard_url": "/admin/dashboard"
        },
        {
            "email": "tech@example.com", 
            "password": "tech123",
            "type": "technician",
            "dashboard_url": "/technician/dashboard"
        },
        {
            "email": "user@example.com",
            "password": "user123", 
            "type": "user",
            "dashboard_url": "/user/dashboard"
        }
    ]
    
    print("🚀 ทดสอบการเข้าถึง dashboard")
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
            
            # Login
            login_response = session.post(f"{base_url}/login", data=login_data, allow_redirects=True)
            
            if login_response.status_code == 200:
                print(f"✅ Login สำเร็จ")
                
                # ทดสอบเข้าถึง dashboard โดยตรง
                dashboard_response = session.get(f"{base_url}{account['dashboard_url']}")
                
                if dashboard_response.status_code == 200:
                    print(f"✅ เข้าถึง {account['dashboard_url']} สำเร็จ")
                elif dashboard_response.status_code == 302:
                    redirect_url = dashboard_response.headers.get('Location', '')
                    print(f"❌ Redirect ไป: {redirect_url}")
                else:
                    print(f"❌ เข้าถึง {account['dashboard_url']} ล้มเหลว - Status: {dashboard_response.status_code}")
                    
            else:
                print(f"❌ Login ล้มเหลว - Status: {login_response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("❌ ไม่สามารถเชื่อมต่อกับเซิร์ฟเวอร์ได้")
            break
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    test_dashboard_access()
