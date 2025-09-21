#!/usr/bin/env python3
"""
สคริปต์ทดสอบการปรับปรุงแดชบอร์ด
"""

import requests

def test_dashboard_improvements():
    """ทดสอบการปรับปรุงแดชบอร์ด"""
    base_url = "http://localhost:5000"
    
    print("🎨 ทดสอบการปรับปรุงแดชบอร์ด")
    print("=" * 60)
    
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
    
    for account in test_accounts:
        print(f"\n👤 ทดสอบ {account['type']}: {account['email']}")
        print("-" * 40)
        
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
                print("✅ Login สำเร็จ")
                
                # ทดสอบเข้าถึง dashboard
                print(f"📡 กำลังเข้าถึง {account['dashboard_url']}...")
                dashboard_response = session.get(f"{base_url}{account['dashboard_url']}")
                
                if dashboard_response.status_code == 200:
                    print("✅ เข้าถึง dashboard สำเร็จ!")
                    
                    # ตรวจสอบการปรับปรุงใหม่
                    improvements = [
                        ("bg-gradient-primary", "Gradient Background"),
                        ("shadow-lg", "Shadow Effect"),
                        ("fw-bold", "Bold Text"),
                        ("fs-5", "Font Size"),
                        ("opacity-75", "Opacity Effect"),
                        ("current-date", "Current Date Display"),
                        ("uploads/", "Profile Image"),
                        ("rounded-circle", "Rounded Profile Image"),
                        ("border-3", "Profile Image Border"),
                        ("fa-3x", "Large Icons"),
                        ("h-100", "Equal Height Cards")
                    ]
                    
                    print("🔍 ตรวจสอบการปรับปรุง:")
                    for check, description in improvements:
                        if check in dashboard_response.text:
                            print(f"  ✅ {description}")
                        else:
                            print(f"  ❌ {description}")
                            
                else:
                    print(f"❌ เข้าถึง dashboard ล้มเหลว - Status: {dashboard_response.status_code}")
                    
            else:
                print(f"❌ Login ล้มเหลว - Status: {login_response.status_code}")
                
        except requests.exceptions.ConnectionError:
            print("❌ ไม่สามารถเชื่อมต่อกับเซิร์ฟเวอร์ได้")
            print("💡 ตรวจสอบว่า Flask app ทำงานอยู่ที่ http://localhost:5000")
        except Exception as e:
            print(f"❌ เกิดข้อผิดพลาด: {e}")

if __name__ == "__main__":
    test_dashboard_improvements()
