import requests
import time
import threading
import os

def ping_uptime():
    """Uptime monitor - botni uxlatmaslik uchun"""
    while True:
        try:
            # UptimeRobot ga ping yuborish
            uptime_url = "https://uptime.ergashevxumoyun31-tech.repl.co"
            response = requests.get(uptime_url, timeout=10)
            print(f"✅ Uptime ping: {response.status_code}")
        except Exception as e:
            print(f"❌ Uptime ping xatoligi: {e}")
        
        # 5 daqiqa kutish
        time.sleep(300)

def start_uptime_monitor():
    """Uptime monitor ni ishga tushirish"""
    print("🔄 Uptime monitor ishga tushmoqda...")
    uptime_thread = threading.Thread(target=ping_uptime, daemon=True)
    uptime_thread.start()
    print("✅ Uptime monitor ishga tushdi!")

if __name__ == "__main__":
    start_uptime_monitor()
