import time

C_RESET  = "\033[0m"
C_BOLD   = "\033[1m"
C_ORANGE = "\033[38;5;208m"
C_GREEN  = "\033[92m"
C_RED    = "\033[91m"
C_WHITE  = "\033[97m"

# ====================================================
# 1. ตรรกะตรวจสอบและหักเงิน Wallet
# ====================================================
def process_payment(wallet_balance, item_price):
    print(f"\n{C_BOLD}[ ระบบชำระเงิน ]{C_RESET} กำลังประมวลผลการจ่ายเงินจำนวน {item_price}.-")
    time.sleep(0.5)
    
    # เงื่อนไข Wallet Balance ต้องมีค่ามากกว่าหรือเท่ากับราคาสินค้า
    if wallet_balance >= item_price:
        # หากเพียงพอ ให้หักยอดเงินสำเร็จ และส่งคืน Wallet Balance ใหม่
        new_balance = wallet_balance - item_price
        print(f"✅ {C_GREEN}ชำระเงินสำเร็จ!{C_RESET} หักเงิน {item_price}.-")
        return new_balance
    else:
        # หากไม่พอ ให้แสดงข้อความแจ้งเตือน Error และส่งคืน Wallet Balance เดิม
        print(f"❌ {C_RED}Error: ยอดเงินใน Wallet ไม่เพียงพอ!{C_RESET} (ขาดอีก {item_price - wallet_balance}.-)")
        return wallet_balance


# ====================================================
# 2. ตรรกะการวนลูปดึงข้อมูลคิวแสดงบนหน้าจอ
# ====================================================
def display_active_queues(queue_list):
    print(f"\n{C_BOLD}{C_ORANGE}==========================================")
    print(" 📋 รายการคิวอาหารที่รอดำเนินการ (Pending) ")
    print(f"=========================================={C_RESET}")
    
    count = 0
    # วนลูปเพื่อคัดกรองและพิมพ์แสดงผลเฉพาะคิวสั่งซื้อที่มี Status เป็น 'Pending'
    for order in queue_list:
        if order["status"] == "Pending":
            print(f" 🔹 {C_BOLD}คิวที่ #{order['queue_id']}{C_RESET} | เมนู: {C_WHITE}{order['menu']}{C_RESET} | ราคา: {C_ORANGE}{order['total_price']}.-{C_RESET}")
            count += 1
            
    if count == 0:
        print(f" ✨ {C_GREEN}ไม่มีคิวอาหารค้างในระบบในขณะนี้{C_RESET}")
    print(f"{C_ORANGE}------------------------------------------{C_RESET}")


# ====================================================
# ส่วนทดสอบระบบ (เดโมสถานการณ์จำลองตามโจทย์)
# ====================================================
if __name__ == "__main__":
    print(f"{C_BOLD}{C_ORANGE}🖥️  WELCOME TO ATC DELIVER BACKEND SYSTEM 🖥️{C_RESET}")
    
    # ข้อมูลจำลองกระเป๋าเงิน (Wallet ของคุณ Septa จากหน้าจอแอป = 500.00 บาท)
    septa_wallet = 500.00
    print(f"👤 ผู้ใช้งาน: {C_BOLD}Septa{C_RESET} | ยอดเงินเริ่มต้นใน Wallet: {C_GREEN}{septa_wallet}.-{C_RESET}")
    
    # ------------------------------------------------
    # ทดสอบฟังก์ชันที่ 1: การหักเงินชำระสินค้า
    # ------------------------------------------------
    # ซื้อไก่ทอด Chicken & Chips ราคา 55 บาท
    septa_wallet = process_payment(septa_wallet, 55.00)
    print(f"💰 ยาคงเหลือใน Wallet ปัจจุบัน: {C_GREEN}{septa_wallet}.-{C_RESET}")
    
    # แกล้งลองซื้อของราคาเกินตัวเพื่อทดสอบระบบดัก Error (เช่น ราคา 600 บาท)
    septa_wallet = process_payment(septa_wallet, 600.00)
    print(f"💰 ยอดเงินคงหลังทดสอบหักเงินพลาด: {C_GREEN}{septa_wallet}.-{C_RESET}")
    
    # ------------------------------------------------
    # ทดสอบฟังก์ชันที่ 2: วนลูปแสดงคิวเฉพาะที่เป็น 'Pending'
    # ------------------------------------------------
    # ข้อมูล List ของคิวทั้งหมดจำลองในระบบ
    mock_orders = [
        {"queue_id": 101, "menu": "Chicken & Chips", "total_price": 55.00, "status": "Pending"},
        {"queue_id": 102, "menu": "Pizza Calzone European", "total_price": 45.00, "status": "Ready"}, # คิวนี้ทำเสร็จแล้ว ไม่ควรแสดงผล
        {"queue_id": 103, "menu": "Buffalo Pizza", "total_price": 60.00, "status": "Pending"},
        {"queue_id": 104, "menu": "Double Burger", "total_price": 85.00, "status": "Pending"}
    ]
    
    # เรียกใช้งานฟังก์ชันแสดงผลคิว
    display_active_queues(mock_orders)
