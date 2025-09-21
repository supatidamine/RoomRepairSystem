#!/usr/bin/env python3
"""
สคริปต์ debug การ login
"""

from app import app, db, User, Technician
from werkzeug.security import check_password_hash

def debug_login():
    """Debug การ login"""
    with app.app_context():
        print("🔍 Debug การ login")
        print("=" * 30)
        
        # ตรวจสอบข้อมูลผู้ใช้
        users = User.query.all()
        print(f"👥 จำนวนผู้ใช้ทั้งหมด: {len(users)}")
        
        for user in users:
            print(f"   ID: {user.id}, Email: {user.email}, Type: {user.user_type}, Name: {user.full_name}")
            
            # ทดสอบรหัสผ่าน
            if user.email == 'tech@example.com':
                if check_password_hash(user.password_hash, 'tech123'):
                    print(f"   ✅ รหัสผ่านถูกต้อง")
                    
                    # ตรวจสอบ technician record
                    technician = Technician.query.filter_by(user_id=user.id).first()
                    if technician:
                        print(f"   ✅ พบ technician record: {technician.employee_id}")
                    else:
                        print(f"   ❌ ไม่พบ technician record")
                else:
                    print(f"   ❌ รหัสผ่านไม่ถูกต้อง")
        
        # ตรวจสอบ technician records
        technicians = Technician.query.all()
        print(f"\n🔧 จำนวนช่างซ่อมทั้งหมด: {len(technicians)}")
        
        for tech in technicians:
            print(f"   ID: {tech.id}, User ID: {tech.user_id}, Employee ID: {tech.employee_id}")

if __name__ == "__main__":
    debug_login()
