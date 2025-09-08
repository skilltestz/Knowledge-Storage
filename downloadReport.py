# Chrom Browser 90%

import pyautogui
import pygetwindow as gw
import pyperclip
import time
import os
import subprocess
from datetime import datetime, timedelta

# ฟังก์ชันเพื่อรับค่าและกำหนดค่า default ถ้าผู้ใช้ไม่กรอก
def get_date_input(prompt, default_date):
    user_input = input(prompt)
    if not user_input:  # ถ้าผู้ใช้ไม่ได้กรอกข้อมูล
        return default_date
    return user_input

# ฟังก์ชันตรวจสอบว่า Chrome เปิดอยู่หรือไม่
def is_chrome_open():
    try:
        result = subprocess.run(['tasklist'], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        return 'chrome.exe' in result.stdout.lower()
    except Exception as e:
        print(f"Error checking Chrome process: {e}")
        return False

# ฟังก์ชันเปิด Google Chrome หรือเปิดแท็บใหม่
def open_chrome():
    if not is_chrome_open():
        print("Google Chrome ยังไม่ได้เปิด, กำลังเปิด...")
        os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")  # สำหรับ Windows 64-bit
        time.sleep(2)
    else:
        print("Google Chrome เปิดอยู่แล้ว, กำลังสลับไปที่ Chrome...")
        chrome_window = None
        for window in gw.getWindowsWithTitle('Google Chrome'):
            chrome_window = window
            break  # เลือกหน้าต่างแรกที่พบ
        if chrome_window:
            chrome_window.activate()
            time.sleep(1)
            pyautogui.hotkey('ctrl', 't')  # เปิดแท็บใหม่
            time.sleep(1)
        else:
            print("ไม่พบหน้าต่าง Google Chrome, กำลังเปิดใหม่...")
            os.startfile("C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe")
            time.sleep(2)

# ฟังก์ชันล็อกอินเข้าสู่ระบบ
def login_to_account(account):
    if account.lower() == "slc":
        pyautogui.click(687, 249)  # คลิกตำแหน่งเลือก SLC
        time.sleep(1.5)
        pyautogui.click(1169, 294)  # คลิกตำแหน่งเข้าใช้งาน
        time.sleep(1.5)
    elif account.lower() == "claire":
        pyautogui.click(854, 268)  # คลิกตำแหน่งเลือก Claire
        time.sleep(1.5)
        pyautogui.click(1169, 294)  # คลิกตำแหน่งเข้าใช้งาน
        time.sleep(1.5)
    else:
        print("บัญชีที่กรอกไม่ถูกต้อง!")
        exit()

# ฟังก์ชันเลือก Report
def select_report(report):
    if report.lower() == "sms":
        pyautogui.click(74, 631)  # คลิกตำแหน่ง HN Report
        time.sleep(1)
        pyautogui.click(67, 673)  # คลิกตำแหน่ง HN Service Report
        time.sleep(1)
    elif report.lower() == "dp":
        pyautogui.click(81, 542)  # คลิกตำแหน่ง Backoffice Report
        time.sleep(1)
        pyautogui.click(75, 888)  # คลิกตำแหน่ง Daily Payment Report
        time.sleep(1)
    elif report.lower() == "dpd":
        pyautogui.click(74, 925)  # คลิกตำแหน่ง Daily Payment Detail Report
        time.sleep(1)
    else:
        print("ไม่พบ Report ที่ระบุ")

# ฟังก์ชันกรอกวันที่เริ่มต้นและวันที่จบ
def enter_dates(start_date, end_date):
    # กรอกวันที่เริ่มต้น
    pyautogui.click(599, 324)
    time.sleep(0.5)
    pyautogui.hotkey('ctrl', 'a')  # เลือกทั้งหมด
    pyautogui.press('delete')  # ลบข้อมูลเดิม
    time.sleep(0.5)
    pyautogui.write(start_date)
    time.sleep(0.5)

    # กรอกวันที่จบ
    pyautogui.click(1148, 329)
    time.sleep(0.5)
    pyautogui.hotkey('ctrl', 'a')  # เลือกทั้งหมด
    pyautogui.press('delete')  # ลบข้อมูลเดิม
    time.sleep(0.5)
    pyautogui.write(end_date)
    time.sleep(0.5)

# ฟังก์ชันค้นหาและ Export Excel (เฉพาะสำหรับ SMS)
def search_and_export(report):
    pyautogui.click(1617, 329)  # คลิกตำแหน่ง Search
    time.sleep(20)

    if report.lower() == "sms":
        pyautogui.click(298, 385)  # คลิกตำแหน่ง Export Excel

# เริ่มต้นการทำงาน
def main():
    today = datetime.today()
    default_end_date = (today - timedelta(days=1)).strftime('%Y-%m-%d')
    default_start_date = (today - timedelta(days=1)).strftime('%Y-%m-%d')
    start_date = get_date_input("กรุณากรอกวันที่เริ่มต้น (YYYY-MM-DD): ", default_start_date)
    end_date = get_date_input("กรุณากรอกวันที่จบ (YYYY-MM-DD): ", default_end_date)

    account = input("กรุณากรอกบัญชี (SLC หรือ Claire): ")
    report = input("Report ที่ต้องการดึง (SMS / DP / DPD): ")

    open_chrome()  # เปิด Chrome
    pyperclip.copy('https://clinic.revones.com/smartclinic/')  # คัดลอก URL
    pyautogui.hotkey('ctrl', 'l')  # เลือกแถบ URL
    time.sleep(1)
    pyautogui.hotkey('ctrl', 'v')  # วาง URL
    pyautogui.press('enter')  # กด Enter
    time.sleep(3)

    pyautogui.click(1013, 583)  # คลิกเพื่อ Login
    time.sleep(2.5)

    login_to_account(account)  # ล็อกอิน

    select_report(report)  # เลือกรูปแบบ Report

    enter_dates(start_date, end_date)  # กรอกวันที่

    search_and_export(report)  # ค้นหาและ Export ถ้าจำเป็น

    print("Completed")

if __name__ == "__main__":
    main()