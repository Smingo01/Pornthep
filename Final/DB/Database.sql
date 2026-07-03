-- ============================================
-- ATC Canteen Database
-- โรงอาหาร ATC - ไฟล์คำสั่ง SQL
-- ============================================

-- ============================================
-- 1. DDL : สร้างตาราง (CREATE TABLE)
-- ============================================

-- ตาราง users เก็บข้อมูลผู้ใช้งาน
-- หมายเหตุ: ใช้ SERIAL แทน AUTO_INCREMENT เพราะฐานข้อมูลนี้เป็น PostgreSQL (Supabase)
-- AUTO_INCREMENT เป็นคำสั่งเฉพาะของ MySQL เท่านั้น ใช้กับ PostgreSQL ไม่ได้
CREATE TABLE users (
    id SERIAL PRIMARY KEY,                  -- รหัสผู้ใช้ (Auto เพิ่มขึ้นเอง)
    name VARCHAR(100) NOT NULL,             -- ชื่อผู้ใช้
    wallet_balance DECIMAL(10,2) NOT NULL DEFAULT 0.00  -- ยอดเงินคงเหลือในกระเป๋าเงิน
);

-- ตาราง orders เก็บข้อมูลคิวการสั่งซื้อ
CREATE TABLE orders (
    queue_id SERIAL PRIMARY KEY,              -- หมายเลขคิว (Auto เพิ่มขึ้นเอง)
    menu VARCHAR(100) NOT NULL,               -- ชื่อเมนูอาหาร
    total_price DECIMAL(10,2) NOT NULL,       -- ราคารวม
    status VARCHAR(20) NOT NULL DEFAULT 'Pending'  -- สถานะ เช่น Pending, Ready
);


-- ============================================
-- 2. DML : เพิ่มข้อมูล (INSERT INTO)
-- ============================================

-- เพิ่มข้อมูลผู้ใช้จำลอง
INSERT INTO users (name, wallet_balance) VALUES
('Somchai', 200.00),
('Suda', 150.00),
('Anan', 50.00);

-- เพิ่มข้อมูลคิวสั่งซื้อจำลอง อย่างน้อย 3 รายการ
INSERT INTO orders (menu, total_price, status) VALUES
('ข้าวผัดกะเพราหมู', 45.00, 'Pending'),
('ก๋วยเตี๋ยวเรือ', 40.00, 'Pending'),
('ข้าวมันไก่', 45.00, 'Ready');


-- ============================================
-- 3. Data Query : ค้นหาข้อมูล (SELECT + WHERE)
-- ============================================

-- ค้นหาและแสดงเฉพาะคิวที่ Status เป็น 'Pending' เท่านั้น
SELECT queue_id, menu, total_price, status
FROM orders
WHERE status = 'Pending';


-- ============================================
-- Bonus: คำสั่ง UPDATE เปลี่ยน Status
-- จากเดิม 'Pending' เป็น 'Ready'
-- (ตัวอย่างนี้เปลี่ยนเฉพาะ queue_id = 1)
-- ============================================
UPDATE orders
SET status = 'Ready'
WHERE queue_id = 1 AND status = 'Pending';