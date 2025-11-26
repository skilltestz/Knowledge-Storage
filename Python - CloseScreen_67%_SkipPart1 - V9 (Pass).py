import time
import os
import sys

# --- [แก้ไขเพิ่มเติม] ป้องกัน Error เรื่อง Emoji บน Windows ---
try:
    if sys.stdout.encoding != 'utf-8':
        sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

# ฟังก์ชันสำหรับปิดโปรแกรมแบบไม่เด้งหายไปทันที
def close_app():
    print("\n[Program Stopped] โปรแกรมหยุดการทำงาน")
    input(">> Press Enter to Exit (กด Enter เพื่อปิดหน้าต่างนี้)...")
    sys.exit()

# ครอบ try ใหญ่สุดเพื่อดักทุก Error ที่อาจทำให้โปรแกรมเด้ง
try:
    # ===== ตรวจสอบ Library =====
    print("Checking Libraries... (กำลังตรวจสอบ Library)")
    try:
        import pyautogui
        import openpyxl
        import pyperclip
        print(">> Library OK (ครบถ้วน)")
    except ImportError as e:
        print(f"\nX Error: Missing Library ({e.name})")
        print("กรุณารันคำสั่งนี้ใน CMD เพื่อติดตั้ง: pip install pyautogui openpyxl pyperclip")
        close_app()

    # ===== ตั้งค่าเบื้องต้น =====
    current_dir = os.getcwd()
    excel_filename = "Packaeg_Databasae.xlsx" # ชื่อไฟล์ต้องตรงเป๊ะ

    # ลองหาไฟล์ Excel
    possible_paths = [
        os.path.join(current_dir, excel_filename),
        os.path.join(current_dir, "MasterPackage_Layer", excel_filename),
        r"C:\Users\burger.ty\Downloads\automate\V1_MasterPackage_Layer\Packaeg_Databasae.xlsx"
    ]

    excel_path = None
    for p in possible_paths:
        if os.path.exists(p):
            excel_path = p
            break

    # --- Path รูปภาพ ---
    base_img_path = r"C:\Users\burger.ty\Downloads\automate\Picture"

    fix_image_path = os.path.join(base_img_path, "fix_btn.png") #ปุ่มแก้ไข
    cart_image_path = os.path.join(base_img_path, "cart_icon.png") #ปุ่มตะกร้า
    setqty_image_path = os.path.join(base_img_path, "fix_qty_yes.png") #ปุ่ม fix qty
    addsubmit_image_path = os.path.join(base_img_path, "submit_btn.png") #ปุ่มยืนยัน
    qtyfield_image_path = os.path.join(base_img_path, "qty_field.png") #ช่องกรอก Qty
    adjustprice_image_path = os.path.join(base_img_path, "adjust_btn.png") #ปุ่มกดเกลี่ยราคา

    SHEET_NAME = "OpenV2"
    START_ROW = 2
    TYPE_INTERVAL = 0.10

    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.15

    # ===== โหลด Excel =====
    if not excel_path:
        print(f"\nX Error: File not found '{excel_filename}'")
        close_app()

    print(f"Loading Excel from: {excel_path}")

    try:
        wb = openpyxl.load_workbook(excel_path, data_only=True)
        if SHEET_NAME not in wb.sheetnames:
            print(f"X Error: Sheet '{SHEET_NAME}' not found")
            close_app()
            
        sheet = wb[SHEET_NAME]
        print(">> Excel Loaded (โหลดสำเร็จ)")
    except Exception as e:
        print(f"X Error loading Excel: {e}")
        close_app()

    # ===== พิกัดกด (POS) ======
    POS = {
        # ส่วน Part 1
        "pkg_add": (216, 267),
        # ... (พิกัดอื่นๆ คงเดิม) ...
        
        # ส่วน Part 2: ค้นหาและตั้งค่า
        "pkg_search": (1771, 343),
        "pkg_fix": (1836, 407),
        "pkg_bom": (1811, 406),

        # ส่วน Part 3: BOM Service & Product
        "pkg_add_ser": (218, 688),
        "pkg_add_pro": (311, 688),
        
        # Sequence ใหม่สำหรับ BOM
        "pkg_add_search": (1201, 171),
        "pkg_add_cart1": (1236, 238),
        "pkg_add_cart2": (1226, 238),
        "pkg_add_fixqty": (764, 434),
        "pkg_add_qty": (951, 380),
        "pkg_add_submit": (1151, 497),
        "pkg_add_ok": (939, 633),

        # ส่วน Part 4: กดปรับราคาหลังจบ Loop
        "pkg_adjust_price": (1805, 882),
        "pkg_adjust_ok": (945, 636)
    }

    def click_at(name, wait=0.3):
        if name not in POS:
            print(f"Warning: POS '{name}' not found")
            return
        x, y = POS[name]
        pyautogui.click(x, y)
        time.sleep(wait)

    def safe_str(val):
        if val is None: return ""
        return str(val).strip()

    # ===== เริ่มต้นทำงาน =====
    max_rows = sheet.max_row
    count_rows = 0
    for r in range(START_ROW, max_rows + 1):
        val = sheet[f"A{r}"].value
        if val is None or str(val).strip() == "": break
        count_rows += 1

    print(f"Total Rows: {count_rows}")

    try:
        user_input = input("Enter number of rounds (ใส่จำนวนรอบ): ").strip()
        if not user_input.isdigit(): raise ValueError("Not a number")
        num_rounds = int(user_input)
    except ValueError:
        print("X Error: Please enter a number only.")
        close_app()

    print("Starting in 5 seconds...")
    time.sleep(5)

    # ===== Loop หลัก =====
    for i in range(num_rounds):
        row = START_ROW + i
        check = safe_str(sheet[f"A{row}"].value)
        pkgid = safe_str(sheet[f"A{row}"].value)
        
        try:
            bom_loops = int(sheet[f"I{row}"].value or 0)
        except ValueError:
            bom_loops = 0

        if not check: break

        print(f"\n=== Round {i+1} (Row {row}) : {pkgid} ===")

        # Part 1: Skip
        pass 
        
        # Part 2: เพิ่ม BOM Items
        if bom_loops > 0:
            print(f"   >>> Step 2: Adding BOM Items ({bom_loops} items)")
            
            # 1. Search Package
            click_at("pkg_search", wait=0.5)
            pyautogui.hotkey("ctrl", "a")
            pyautogui.press("delete") 
            time.sleep(0.1)
            pyperclip.copy(pkgid)
            pyautogui.hotkey("ctrl", "v")
            pyautogui.press("enter") 
            time.sleep(1.5)
            
            # 2. กดปุ่ม Fix (Image Search 1)
            print("      > [Img 1/6] Searching for Fix Button...")
            fix_clicked = False
            fix_search_region = (1785, 390, 75, 40) # ขยาย Region ให้กว้างขึ้นเล็กน้อย
            	
            if os.path.exists(fix_image_path):
                start_search = time.time()
                while time.time() - start_search < 5.0:
                    try:
                        loc = pyautogui.locateCenterOnScreen(fix_image_path, region=fix_search_region, confidence=0.8, grayscale=True)
                        if loc:
                            pyautogui.click(loc)
                            fix_clicked = True
                            print("        Found Fix Btn")
                            break
                    except: pass
                    time.sleep(0.1)
            
            if not fix_clicked:
                print("        Fix Image not found. Using POS...")
                click_at("pkg_bom", wait=0.1) 
            
            time.sleep(1.5) # รอหน้า Edit โหลด
            
            # 3. วนลูปเพิ่ม Item BOM
            for k in range(bom_loops):
                col_type_idx = 10 + (k * 3)
                col_id_idx   = 11 + (k * 3)
                col_qty_idx  = 12 + (k * 3)

                item_type = safe_str(sheet.cell(row=row, column=col_type_idx).value) 
                item_id   = safe_str(sheet.cell(row=row, column=col_id_idx).value)    
                item_qty  = safe_str(sheet.cell(row=row, column=col_qty_idx).value)  

                print(f"      - Item {k+1}/{bom_loops}: {item_id} (Qty: {item_qty})")

                if not item_type: continue

                # เลือก Type
                if "Product" in item_type:
                    click_at("pkg_add_pro", wait=0.5)
                elif "Service" in item_type:
                    click_at("pkg_add_ser", wait=0.5)
                else:
                    continue

                # Search Item ID
                click_at("pkg_add_search", wait=0.3)
                pyautogui.hotkey("ctrl", "a")
                pyperclip.copy(item_id)
                pyautogui.hotkey("ctrl", "v")
                pyautogui.press("enter") 
                time.sleep(1.5)

                # --- Image Search 2: Cart Icon ---
                print("      > [Img 2/6] Searching for Cart Icon...")
                cart_clicked = False
                cart_search_region = (1200, 200, 100, 50) # Region ปรับปรุงแล้ว
            
                if os.path.exists(cart_image_path):
                    start_search = time.time()
                    while time.time() - start_search < 5.0:
                        try:
                            loc = pyautogui.locateCenterOnScreen(cart_image_path, region=cart_search_region, confidence=0.8, grayscale=True)
                            if loc:
                                pyautogui.click(loc)
                                cart_clicked = True
                                print("        Found Cart Btn")
                                break
                        except: pass
                        time.sleep(0.1)
            
                if not cart_clicked:
                    print("        Cart Image not found. Using POS...")
                    click_at("pkg_add_cart1", wait=0.2)
                    click_at("pkg_add_cart2", wait=0.2)
            
                time.sleep(1) # รอหน้า Edit โหลด

                # --- Image Search 3: Set Qty Button ---
                print("      > [Img 3/6] Searching for Set Qty Icon...")
                setqty_clicked = False # เปลี่ยนชื่อตัวแปรไม่ให้ซ้ำ
                qty_search_region = (740, 410, 60, 100) 
            
                if os.path.exists(setqty_image_path):
                    start_search = time.time()
                    while time.time() - start_search < 2.0:
                        try:
                            loc = pyautogui.locateCenterOnScreen(setqty_image_path, region=qty_search_region, confidence=0.7, grayscale=True)
                            if loc:
                                pyautogui.click(loc)
                                setqty_clicked = True
                                print("        Found Qty Btn")
                                break
                        except: pass
                        time.sleep(0.1)
            
                if not setqty_clicked:
                    print("        Set Qty Image not found. Using POS...")
                    click_at("pkg_add_fixqty", wait=0.2)
            
                time.sleep(1) # รอหน้า Edit โหลด

                # --- Image Search 4: Qty Field ---
                print("      > [Img 4/6] Searching for Qty Field...")
                qty_clicked = False
                qtyfield_search_region = (870, 358, 190, 100)
            
                if os.path.exists(qtyfield_image_path):
                    start_search = time.time()
                    while time.time() - start_search < 3.0:
                        try:
                            loc = pyautogui.locateCenterOnScreen(qtyfield_image_path, region=qtyfield_search_region, confidence=0.8, grayscale=True)
                            if loc:
                                pyautogui.click(loc)
                                qty_clicked = True
                                print("        Found Submit Btn")
                                break
                        except: pass
                        time.sleep(0.1)
            
                if not qty_clicked:
                    print("        Qty Field Image not found. Using Fallback.")
                    click_at("pkg_add_qty", wait=0.2)
            
                time.sleep(1) # รอหน้า Edit โหลด
               
                # --- Remark : กรอกจำนวน Qty ---                
                # ใส่จำนวน
                pyautogui.hotkey("ctrl", "a")
                pyautogui.press("delete")
                time.sleep(0.1)
                pyperclip.copy(item_qty)
                pyautogui.hotkey("ctrl", "v")
                time.sleep(0.3)
                
                # กด Fix Qty อีกครั้งเพื่อ Confirm (ตาม Logic เดิม)
                # if setqty_clicked:
                    # ถ้าเจอปุ่มรูปภาพ ก็กดที่เดิมได้
                    # pass 
                click_at("pkg_add_fixqty", wait=0.5)

                # --- Image Search 5: Submit Item ---
                print("      > [Img 5/6] Searching for Submit Icon...")
                submit_clicked = False
                submit_search_region = (1080, 480, 100, 100)
            
                if os.path.exists(setqty_image_path):
                    start_search = time.time()
                    while time.time() - start_search < 3.0:
                        try:
                            loc = pyautogui.locateCenterOnScreen(addsubmit_image_path, region=submit_search_region, confidence=0.8, grayscale=True)
                            if loc:
                                pyautogui.click(loc)
                                submit_clicked = True
                                print("        Found Submit Btn")
                                break
                        except: pass
                        time.sleep(0.1)
            
                if not submit_clicked:
                    print("        Submit Image not found. Using Fallback.")
                    click_at("pkg_add_submit", wait=0.2)
            
                time.sleep(1) # รอหน้า Edit โหลด

                # --- Image Search 6: Submit Item ---
                click_at("pkg_add_ok", wait=2.5)
                time.sleep(2.0)

            # Scroll Down
            pyautogui.scroll(-1000),time.sleep(0.5)

            # --- Image Search 6: Adjust Price Button ---
            print("      > [Img 6/6] Searching for Adjust Price Button...")
            adjust_clicked = False
            adjustprice_search_region = (1780, 860, 90, 100)
            
            if os.path.exists(adjustprice_image_path):
                start_search = time.time()
                while time.time() - start_search < 3.0:
                    try:
                        loc = pyautogui.locateCenterOnScreen(adjustprice_image_path, region=adjustprice_search_region, confidence=0.8, grayscale=True)
                        if loc:
                            pyautogui.click(loc)
                            adjust_clicked = True
                            print("        Found Submit Btn")
                            break
                    except: pass
                    time.sleep(0.1)
            
            if not adjust_clicked:
                print("        Adjust Price Button Image not found. Using Fallback.")
                click_at("pkg_adjust_price", wait=0.2)
            
            time.sleep(1) # รอหน้า Edit โหลด
            click_at("pkg_adjust_ok", wait=1.5)

            # Scroll Up
            pyautogui.scroll(2000),time.sleep(0.5)

        print(f"Finish Round {i+1} (Row {row})")
        print("-" * 30)

    print("\n[Done] All jobs finished.")

except KeyboardInterrupt:
    print("\nStopped by User")
except Exception as e:
    # ดักจับ Error ทุกอย่างที่นี่ เพื่อไม่ให้หน้าจอเด้งปิด
    import traceback
    print(f"\n\n!!! CRITICAL ERROR !!!")
    print(f"Error: {e}")
    traceback.print_exc()

# สุดท้ายยังไงก็ต้องรอ Input
input("\n>> Press Enter to Exit...")
