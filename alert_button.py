import time
import RPi.GPIO as GPIO
import requests

BOT_TOKEN = "8644933076:AAGr-VY9Db9kCJrnTnvRyKXAsTMumsoLunk"
CHAT_ID = "8560973759"
TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

GPIO.setmode(GPIO.BOARD)
GPIO.setup(7, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

button_pressed = False

def send_telegram_message(text):
    payload = {
        "chat_id": CHAT_ID,
        "text": text
    }
    requests.post(TELEGRAM_URL, data=payload)

while True:
    if GPIO.input(7) == GPIO.HIGH and not button_pressed:
        print("Someone pressed the alert button!")
        send_telegram_message("Someone pressed the alert button!")
        button_pressed = True
    elif GPIO.input(7) == GPIO.LOW:
        button_pressed = False

    time.sleep(0.1)

