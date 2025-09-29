from flask import Flask
import threading
import time

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is running! 🚀"

@app.route('/ping')
def ping():
    return "Pong! ✅"

def run_flask():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    """Botni uxlatmaslik uchun Flask server"""
    print("🔄 Keep alive server ishga tushmoqda...")
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    print("✅ Keep alive server ishga tushdi!")

if __name__ == "__main__":
    keep_alive()
