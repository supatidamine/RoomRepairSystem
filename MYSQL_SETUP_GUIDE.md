# 📋 คู่มือการติดตั้งและตั้งค่า MySQL สำหรับระบบแจ้งซ่อมห้องพัก

## 🚀 วิธีติดตั้ง MySQL Server บน Windows

### วิธีที่ 1: ดาวน์โหลดจากเว็บไซต์อย่างเป็นทางการ (แนะนำ)

1. **ไปที่เว็บไซต์ MySQL**: https://dev.mysql.com/downloads/mysql/
2. **เลือก MySQL Community Server** สำหรับ Windows
3. **ดาวน์โหลด MySQL Installer** (ไฟล์ .msi)
4. **รันไฟล์ติดตั้ง** และทำตามขั้นตอน:
   - เลือก "Developer Default" หรือ "Server only"
   - ตั้งรหัสผ่านสำหรับ root user
   - จำรหัสผ่านไว้ใช้ในการเชื่อมต่อ

### วิธีที่ 2: ใช้ XAMPP (ง่ายและรวดเร็ว)

1. **ดาวน์โหลด XAMPP**: https://www.apachefriends.org/download.html
2. **ติดตั้ง XAMPP** (จะรวม MySQL, Apache, PHP)
3. **เปิด XAMPP Control Panel**
4. **เริ่ม MySQL Service** (คลิก Start ตรง MySQL)

### วิธีที่ 3: ใช้ Chocolatey (สำหรับผู้ใช้ Command Line)

```bash
# ติดตั้ง Chocolatey ก่อน (ถ้ายังไม่มี)
# จากนั้นรันคำสั่ง:
choco install mysql

# หรือใช้ winget
winget install Oracle.MySQL
```

## ⚙️ การตั้งค่าหลังติดตั้ง

### 1. ตรวจสอบการติดตั้ง

เปิด Command Prompt และรัน:
```bash
mysql --version
```

หากแสดงเวอร์ชัน MySQL แสดงว่าติดตั้งสำเร็จ

### 2. เข้าสู่ MySQL

```bash
mysql -u root -p
```
ใส่รหัสผ่านที่ตั้งไว้ตอนติดตั้ง

### 3. ตั้งค่าฐานข้อมูล

```sql
-- สร้างฐานข้อมูล
CREATE DATABASE room_repair_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

-- ใช้ฐานข้อมูล
USE room_repair_system;

-- ตรวจสอบฐานข้อมูล
SHOW DATABASES;
```

## 🔧 การใช้สคริปต์ตั้งค่าอัตโนมัติ

### 1. แก้ไขรหัสผ่านในไฟล์ setup_mysql.py

เปิดไฟล์ `setup_mysql.py` และแก้ไขรหัสผ่าน MySQL:

```python
# เปลี่ยนบรรทัดนี้:
password='',  # เปลี่ยนเป็นรหัสผ่านของคุณ

# เป็น:
password='your_mysql_password',  # รหัสผ่าน MySQL ของคุณ
```

### 2. รันสคริปต์ตั้งค่า

```bash
python setup_mysql.py
```

สคริปต์จะทำการ:
- ✅ ทดสอบการเชื่อมต่อ MySQL
- ✅ สร้างฐานข้อมูล room_repair_system
- ✅ Import โครงสร้างตารางจาก database_schema.sql
- ✅ สร้างข้อมูลทดสอบ (แอดมิน, ช่าง, ผู้ใช้)

## 🧪 ข้อมูลทดสอบที่สร้างขึ้น

### บัญชีแอดมิน
- **Username**: admin
- **Password**: admin123
- **Email**: admin@example.com

### บัญชีช่างซ่อม
- **TECH001**: สมชาย ใจดี (ไฟฟ้า)
- **TECH002**: สมหญิง เก่ง (ประปา)  
- **TECH003**: สมศักดิ์ เร็ว (แอร์)

### บัญชีผู้ใช้ทดสอบ
- **user001**: สมหมาย ดีใจ (ห้อง 101)
- **user002**: สมศรี ร่าเริง (ห้อง 102)
- **Password**: user123

## 🔍 การแก้ไขปัญหา

### ปัญหา: 'mysql' is not recognized

**วิธีแก้**:
1. เพิ่ม MySQL ลงใน PATH Environment Variable
2. หรือใช้ full path: `C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe`

### ปัญหา: Access denied for user 'root'@'localhost'

**วิธีแก้**:
1. ตรวจสอบรหัสผ่าน
2. รีเซ็ตรหัสผ่าน MySQL:
```sql
ALTER USER 'root'@'localhost' IDENTIFIED BY 'new_password';
FLUSH PRIVILEGES;
```

### ปัญหา: Can't connect to MySQL server

**วิธีแก้**:
1. ตรวจสอบว่า MySQL Service ทำงานอยู่
2. เริ่ม MySQL Service:
   - Windows Services: `services.msc`
   - หรือใช้ XAMPP Control Panel

## 📞 การเชื่อมต่อจาก Python

### ตรวจสอบการเชื่อมต่อ

```python
import pymysql

try:
    connection = pymysql.connect(
        host='localhost',
        user='root',
        password='your_password',
        database='room_repair_system',
        charset='utf8mb4'
    )
    print("✅ เชื่อมต่อฐานข้อมูลสำเร็จ!")
    connection.close()
except Exception as e:
    print(f"❌ ไม่สามารถเชื่อมต่อได้: {e}")
```

## 🎯 ขั้นตอนต่อไป

1. **รันสคริปต์ตั้งค่า**: `python setup_mysql.py`
2. **ทดสอบแอปพลิเคชัน**: `python app.py`
3. **เปิดเบราว์เซอร์**: http://localhost:5000
4. **เข้าสู่ระบบด้วยบัญชีทดสอบ**

---

💡 **หมายเหตุ**: หากพบปัญหาใดๆ กรุณาตรวจสอบ log ไฟล์หรือติดต่อผู้ดูแลระบบ
