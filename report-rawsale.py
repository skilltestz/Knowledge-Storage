import pyautogui
import pygetwindow as gw
import pyperclip
import time
import os
import subprocess
from datetime import datetime, timedelta

# ===== PyAutoGUI safety =====
pyautogui.FAILSAFE = True   # เลื่อนเมาส์ไปมุมซ้ายบนสุดเพื่อหยุดสคริปต์ได้
pyautogui.PAUSE = 0.15      # หน่วงระหว่าง action แต่ละคำสั่งเล็กน้อย

# ---------- Utils ----------
def is_chrome_open():
    try:
        result = subprocess.run(['tasklist'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return 'chrome.exe' in result.stdout.lower()
    except Exception as e:
        print(f"Error checking Chrome process: {e}")
        return False

def open_chrome():
    if not is_chrome_open():
        print("Google Chrome ยังไม่ได้เปิด, กำลังเปิด...")
        # ปรับ path ให้ตรงกับเครื่องคุณ
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
        time.sleep(2.5)
    else:
        print("Google Chrome เปิดอยู่แล้ว, กำลังสลับไปที่ Chrome...")
        chrome_window = None
        for window in gw.getWindowsWithTitle('Google Chrome'):
            chrome_window = window
            break
        if chrome_window:
            try:
                chrome_window.activate()
            except Exception:
                pass
            time.sleep(1)
        else:
            print("ไม่พบหน้าต่าง Google Chrome, กำลังเปิดใหม่...")
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
            time.sleep(2.5)

def login_to_account(account):
    acct = account.lower().strip()
    if acct == "slc":
        pyautogui.click(687, 249)   # ปรับตาม UI จริง
        time.sleep(1.5)
        pyautogui.click(1169, 294)
        time.sleep(1.5)
    elif acct == "claire":
        pyautogui.click(854, 268)
        time.sleep(1.5)
        pyautogui.click(1169, 294)
        time.sleep(1.5)
    else:
        raise ValueError("บัญชีที่กรอกไม่ถูกต้อง! (รองรับ: slc, claire)")

def select_report(report):
    r = report.lower().strip()
    if r == "sms":
        pyautogui.click(74, 631)   # HN Report
        time.sleep(1)
        pyautogui.click(67, 673)   # HN Service Report
        time.sleep(1)
    elif r == "dp":
        pyautogui.click(81, 542)   # Backoffice Report
        time.sleep(1)
        pyautogui.click(75, 888)   # Daily Payment Report
        time.sleep(1)
    elif r == "dpd":
        pyautogui.click(81, 542)   # Backoffice Report
        time.sleep(1)
        pyautogui.click(74, 925)   # Daily Payment Detail Report
        time.sleep(1)
    else:
        raise ValueError("ไม่พบ Report ที่ระบุ (รองรับ: sms, dp, dpd)")

# ---------- Date entry ----------
def first_enter_dates(first_half_start, first_half_end, report):
    r = report.lower().strip()
    if r == "sms" or r == "dp":
        # ช่องเริ่มต้น
        pyautogui.click(599, 324)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(first_half_start)
        time.sleep(0.4)
        # ช่องสิ้นสุด
        pyautogui.click(1148, 329)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(first_half_end)
        time.sleep(0.4)

    elif r == "dpd":
        # ช่องเริ่มต้น
        pyautogui.click(922, 347)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(first_half_start)
        time.sleep(0.4)
        # ช่องสิ้นสุด
        pyautogui.click(1290, 329)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(first_half_end)
        time.sleep(0.4)
    elif r == "all":
        # ช่องเริ่มต้น
        pyautogui.click(599, 324)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(first_half_start)
        time.sleep(0.4)
        # ช่องสิ้นสุด
        pyautogui.click(1148, 329)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(first_half_end)
        time.sleep(0.4)
    else:
        raise ValueError("Report ไม่รองรับ")

def second_enter_dates(second_half_start, second_half_end, report):
    r = report.lower().strip()
    if r == "sms" or r == "dp":
        # ช่องเริ่มต้น
        pyautogui.click(599, 324)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(second_half_start)
        time.sleep(0.4)
        # ช่องสิ้นสุด
        pyautogui.click(1148, 329)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(second_half_end)
        time.sleep(0.4)

    elif r == "dpd":
        # ช่องเริ่มต้น
        pyautogui.click(922, 347)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(second_half_start)
        time.sleep(0.4)
        # ช่องสิ้นสุด
        pyautogui.click(1290, 329)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(second_half_end)
        time.sleep(0.4)
    elif r == "all":
        # ช่องเริ่มต้น
        pyautogui.click(599, 324)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(second_half_start)
        time.sleep(0.4)
        # ช่องสิ้นสุด
        pyautogui.click(1148, 329)
        time.sleep(0.75)
        pyautogui.hotkey('ctrl', 'a')
        pyautogui.press('delete')
        time.sleep(0.4)
        pyautogui.write(second_half_end)
        time.sleep(0.4)
    else:
        raise ValueError("Report ไม่รองรับ")

# ---------- Search & Export ----------
def search_and_export(report):
    # ปุ่ม Search
    pyautogui.click(1617, 329)
    time.sleep(60)  # รอผลค้นหา/โหลดข้อมูล

    r = report.lower().strip()
    if r == "sms":
        pyautogui.click(298, 415)
    elif r == "dp":
        pyautogui.click(297, 415)
    elif r == "dpd":
        pyautogui.click(290, 430)
        time.sleep(0.5)
        pyautogui.click(295, 382)
    elif r == "all":
        pyautogui.click(938, 664)
        time.sleep(0.5)
        pyautogui.click(294, 389)
        time.sleep(0.5)
        pyautogui.click(299, 340)
    else:
        raise ValueError("Report ไม่รองรับ")

# ---------- Main workflow ----------
def process_monthly_reports(start_year=2024, start_month=1, end_month=12, account="slc", report="dpd"):
    for month in range(start_month, end_month + 1):
        # 1–15
        first_half_start = f"{start_year}-{month:02d}-01"
        first_half_end   = f"{start_year}-{month:02d}-15"

        # 16–สิ้นเดือน
        if month == 12:
            second_half_start = f"{start_year}-{month:02d}-16"
            second_half_end   = f"{start_year}-{month:02d}-31"
        else:
            next_month_first = datetime(start_year, month + 1, 1)
            last_day = (next_month_first - timedelta(days=1)).strftime('%Y-%m-%d')
            second_half_start = f"{start_year}-{month:02d}-16"
            second_half_end   = last_day

        print(f"[Month {month:02d}] (First Half)  {first_half_start} → {first_half_end}")
        print(f"[Month {month:02d}] (Second Half) {second_half_start} → {second_half_end}")

        open_chrome()
        # รอบแรก
        first_enter_dates(first_half_start, first_half_end, report)
        search_and_export(report)
        time.sleep(2)

        # รอบสอง
        second_enter_dates(second_half_start, second_half_end, report)
        search_and_export(report)
        time.sleep(2)

        print(f"เสร็จสิ้นช่วง {first_half_start} ถึง {second_half_end}\n")

def main():
    # ตั้งค่าที่นี่ตามจริงของคุณ
    process_monthly_reports(
        start_year=2025,
        start_month=6,
        end_month=8,
        account="claire",   # หรือ "claire"
        report="all"     # "sms" | "dp" | "dpd" | "all"
    )

if __name__ == "__main__":
    main()
