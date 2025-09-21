-- ฐานข้อมูลระบบแจ้งซ่อมห้องพัก
-- สร้างฐานข้อมูล
CREATE DATABASE IF NOT EXISTS room_repair_system CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE room_repair_system;

-- ตารางผู้ใช้งาน
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(128) NOT NULL,
    full_name VARCHAR(100) NOT NULL,
    phone VARCHAR(20),
    line_id VARCHAR(50),
    room_number VARCHAR(10),
    profile_image VARCHAR(200),
    user_type ENUM('user', 'admin', 'technician') DEFAULT 'user',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- ตารางช่างซ่อม
CREATE TABLE technicians (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    employee_id VARCHAR(20) UNIQUE NOT NULL,
    specialization VARCHAR(100),
    status ENUM('active', 'inactive') DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ตารางการแจ้งซ่อม
CREATE TABLE repair_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    technician_id INT,
    room_number VARCHAR(10) NOT NULL,
    repair_type ENUM('plumbing', 'electrical', 'furniture', 'air_conditioning', 'internet', 'other') NOT NULL,
    description TEXT NOT NULL,
    image_path VARCHAR(200),
    status ENUM('pending', 'assigned', 'in_progress', 'completed', 'cancelled') DEFAULT 'pending',
    priority ENUM('low', 'medium', 'high', 'urgent') DEFAULT 'medium',
    admin_notes TEXT,
    completion_image VARCHAR(200),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    completed_at TIMESTAMP NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (technician_id) REFERENCES technicians(id) ON DELETE SET NULL
);

-- ตารางการแจ้งเตือน
CREATE TABLE notifications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    message TEXT NOT NULL,
    type ENUM('info', 'success', 'warning', 'error') DEFAULT 'info',
    is_read BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ตารางประวัติการซ่อม
CREATE TABLE repair_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    repair_request_id INT NOT NULL,
    status_from VARCHAR(20),
    status_to VARCHAR(20) NOT NULL,
    notes TEXT,
    updated_by INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (repair_request_id) REFERENCES repair_requests(id) ON DELETE CASCADE,
    FOREIGN KEY (updated_by) REFERENCES users(id) ON DELETE CASCADE
);

-- สร้าง Indexes เพื่อเพิ่มประสิทธิภาพ
CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_user_type ON users(user_type);
CREATE INDEX idx_repair_requests_status ON repair_requests(status);
CREATE INDEX idx_repair_requests_created_at ON repair_requests(created_at);
CREATE INDEX idx_repair_requests_technician_id ON repair_requests(technician_id);
CREATE INDEX idx_repair_requests_user_id ON repair_requests(user_id);
CREATE INDEX idx_notifications_user_id ON notifications(user_id);
CREATE INDEX idx_notifications_is_read ON notifications(is_read);

-- ข้อมูลเริ่มต้น
-- สร้างแอดมินเริ่มต้น
INSERT INTO users (email, password_hash, full_name, user_type) VALUES 
('admin@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8K8K8K8', 'Administrator', 'admin');

-- ข้อมูลตัวอย่างช่างซ่อม
INSERT INTO users (email, password_hash, full_name, phone, user_type) VALUES 
('tech1@example.com', '$2b$12$LQvเกิ3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8K8K8K8', 'ช่างซ่อม 1', '081-234-5678', 'technician'),
('tech2@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8K8K8K8', 'ช่างซ่อม 2', '082-345-6789', 'technician');

INSERT INTO technicians (user_id, employee_id, specialization) VALUES 
(2, 'TECH001', 'ระบบประปาและไฟฟ้า'),
(3, 'TECH002', 'เครื่องปรับอากาศและเฟอร์นิเจอร์');

-- ข้อมูลตัวอย่างผู้ใช้
INSERT INTO users (email, password_hash, full_name, phone, line_id, room_number, user_type) VALUES 
('user1@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8K8K8K8', 'ผู้ใช้ 1', '083-456-7890', 'user1_line', '101', 'user'),
('user2@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj4J/8K8K8K8', 'ผู้ใช้ 2', '084-567-8901', 'user2_line', '102', 'user');

-- ข้อมูลตัวอย่างการแจ้งซ่อม
INSERT INTO repair_requests (user_id, room_number, repair_type, description, status, priority) VALUES 
(4, '101', 'plumbing', 'ก๊อกน้ำรั่ว', 'pending', 'medium'),
(5, '102', 'electrical', 'ปลั๊กไฟไม่ทำงาน', 'assigned', 'high'),
(4, '101', 'air_conditioning', 'เครื่องปรับอากาศไม่เย็น', 'completed', 'urgent');

-- อัปเดตการแจ้งซ่อมที่มอบหมายแล้ว
UPDATE repair_requests SET technician_id = 1 WHERE id = 2;
UPDATE repair_requests SET technician_id = 2, completed_at = NOW() WHERE id = 3;
