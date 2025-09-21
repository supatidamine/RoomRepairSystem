# ระบบแจ้งซ่อมห้องพัก (Room Repair System)

ระบบจัดการการแจ้งซ่อมสำหรับห้องพักที่มีการแบ่งสิทธิ์การใช้งาน 3 ระดับ ได้แก่ ผู้ใช้งานทั่วไป ช่างซ่อม และแอดมิน

## คุณสมบัติหลัก

### 👤 ผู้ใช้งานทั่วไป
- สมัครสมาชิกและเข้าสู่ระบบ
- แจ้งซ่อมพร้อมอัปโหลดรูปภาพ
- ดูสถานะการซ่อมแบบเรียลไทม์
- จัดการโปรไฟล์ส่วนตัว
- ประวัติการแจ้งซ่อม

### 🔧 ช่างซ่อม
- ดูรายการงานที่ได้รับมอบหมาย
- อัปเดตสถานะการซ่อม
- อัปโหลดรูปภาพหลังซ่อมเสร็จ
- จัดการโปรไฟล์และข้อมูลส่วนตัว
- ประวัติการทำงาน

### 👨‍💼 แอดมิน
- แดชบอร์ดพร้อมแผนภูมิสถิติ
- จัดการรายการแจ้งซ่อมทั้งหมด
- มอบหมายงานให้ช่างซ่อม
- จัดการข้อมูลช่างซ่อม
- ระบบรายงานและสถิติ

## เทคโนโลยีที่ใช้

- **Backend**: Python Flask
- **Database**: MySQL
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5
- **Charts**: Chart.js
- **Icons**: Font Awesome

## การติดตั้ง

### ข้อกำหนดระบบ
- Python 3.8+
- MySQL 5.7+
- pip (Python package manager)

### ขั้นตอนการติดตั้ง

1. **Clone โปรเจค**
   ```bash
   git clone <repository-url>
   cd RoomRepairSystem
   ```

2. **สร้าง Virtual Environment**
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **ติดตั้ง Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **ตั้งค่าฐานข้อมูล**
   - สร้างฐานข้อมูล MySQL ชื่อ `room_repair_system`
   - รันไฟล์ `database_schema.sql` เพื่อสร้างตารางและข้อมูลเริ่มต้น

5. **ตั้งค่า Environment Variables**
   สร้างไฟล์ `.env` ในโฟลเดอร์หลัก:
   ```env
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=mysql://username:password@localhost/room_repair_system
   ```

6. **รันแอปพลิเคชัน**
   ```bash
   python app.py
   ```

7. **เข้าถึงระบบ**
   เปิดเบราว์เซอร์ไปที่ `http://localhost:5000`

## บัญชีทดสอบ

### แอดมิน
- **อีเมล**: admin@example.com
- **รหัสผ่าน**: admin123

### ช่างซ่อม
- **อีเมล**: tech1@example.com
- **รหัสผ่าน**: tech123

### ผู้ใช้ทั่วไป
- **อีเมล**: user1@example.com
- **รหัสผ่าน**: user123

## โครงสร้างโปรเจค

```
RoomRepairSystem/
├── app.py                 # ไฟล์หลักของแอปพลิเคชัน
├── database_schema.sql    # โครงสร้างฐานข้อมูล
├── requirements.txt       # Dependencies
├── README.md             # เอกสารนี้
├── static/               # ไฟล์ Static
│   ├── css/
│   │   └── style.css     # CSS หลัก
│   ├── js/
│   │   └── main.js       # JavaScript หลัก
│   └── uploads/          # ไฟล์ที่อัปโหลด
└── templates/            # HTML Templates
    ├── base.html         # Template หลัก
    ├── index.html        # หน้าแรก
    ├── auth/             # หน้า Login/Register
    ├── admin/            # หน้าแอดมิน
    ├── technician/       # หน้าช่างซ่อม
    └── user/             # หน้าผู้ใช้
```

## การใช้งาน

### สำหรับผู้ใช้ใหม่
1. ไปที่หน้าแรกและคลิก "สมัครสมาชิก"
2. กรอกข้อมูลส่วนตัวและสร้างบัญชี
3. เข้าสู่ระบบและเริ่มแจ้งซ่อม

### สำหรับแอดมิน
1. เข้าสู่ระบบด้วยบัญชีแอดมิน
2. ดูแดชบอร์ดและสถิติการแจ้งซ่อม
3. จัดการรายการแจ้งซ่อมและมอบหมายงาน
4. เพิ่ม/แก้ไขข้อมูลช่างซ่อม

### สำหรับช่างซ่อม
1. เข้าสู่ระบบด้วยบัญชีช่างซ่อม
2. ดูงานที่ได้รับมอบหมาย
3. อัปเดตสถานะการซ่อม
4. อัปโหลดรูปภาพหลังซ่อมเสร็จ

## API Endpoints

### Authentication
- `POST /login` - เข้าสู่ระบบ
- `POST /register` - สมัครสมาชิก
- `GET /logout` - ออกจากระบบ

### Admin APIs
- `GET /admin/dashboard` - แดชบอร์ดแอดมิน
- `GET /admin/repair-requests` - รายการแจ้งซ่อม
- `GET /admin/technicians` - จัดการช่างซ่อม
- `POST /admin/assign-repair/<id>` - มอบหมายงาน

### Technician APIs
- `GET /technician/dashboard` - แดชบอร์ดช่างซ่อม
- `POST /technician/update-status/<id>` - อัปเดตสถานะ

### User APIs
- `GET /user/dashboard` - แดชบอร์ดผู้ใช้
- `POST /user/repair-request` - แจ้งซ่อม

### Chart APIs
- `GET /api/repair-stats` - สถิติรายเดือน
- `GET /api/repair-types` - สถิติประเภทการซ่อม

## การพัฒนาต่อ

### การเพิ่มฟีเจอร์ใหม่
1. เพิ่ม Route ใหม่ใน `app.py`
2. สร้าง Template ในโฟลเดอร์ `templates/`
3. เพิ่ม CSS/JS ถ้าจำเป็น
4. อัปเดตฐานข้อมูลถ้าต้องการ

### การปรับแต่ง UI
- แก้ไขไฟล์ `static/css/style.css` สำหรับสไตล์
- แก้ไขไฟล์ `static/js/main.js` สำหรับฟังก์ชัน JavaScript
- ใช้ Bootstrap classes สำหรับการจัดวาง

## การแก้ไขปัญหา

### ปัญหาการเชื่อมต่อฐานข้อมูล
- ตรวจสอบการตั้งค่า MySQL
- ตรวจสอบ username/password ใน connection string
- ตรวจสอบว่าฐานข้อมูลถูกสร้างแล้ว

### ปัญหาการอัปโหลดไฟล์
- ตรวจสอบสิทธิ์การเขียนในโฟลเดอร์ `static/uploads/`
- ตรวจสอบขนาดไฟล์ที่อัปโหลด
- ตรวจสอบประเภทไฟล์ที่อนุญาต

### ปัญหา Session
- ตรวจสอบ SECRET_KEY ใน environment variables
- ตรวจสอบการตั้งค่า session ใน Flask

## การสนับสนุน

หากพบปัญหาหรือต้องการความช่วยเหลือ:
1. ตรวจสอบ log ใน terminal
2. ดู error messages ในเบราว์เซอร์
3. ตรวจสอบการตั้งค่าต่างๆ ตามเอกสาร

## License

โปรเจคนี้เป็น open source และสามารถนำไปพัฒนาต่อได้

---

**หมายเหตุ**: ระบบนี้เป็นโครงสร้างพื้นฐานที่สามารถพัฒนาต่อได้ตามความต้องการ
#   t e a m  
 