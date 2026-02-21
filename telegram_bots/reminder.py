#!/usr/bin/env python3
"""
Simple Telegram Bot for Exam Reminders.

This bot sends periodic reminders about exam dates to a specific group.
"""

import threading
import schedule
import time
import datetime
import telebot
import requests
import os

# Initialize the Telegram Bot with your API token
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
if not BOT_TOKEN:
    print("Error: TELEGRAM_BOT_TOKEN environment variable not set.")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN)

URL = "https://api.keybit.ir/hadis"
GROUP_ID = -1001788579325  # Replace with your Telegram group ID

# Define your specific dates and events
events = {
    "2024-06-11 13:30": "زبان عمومی",
    "2024-06-13 09:00": "ریاضی ۲",
    "2024-06-16 09:00": "فیزیک ۳",
    "2024-06-18 09:00": "ریاضی ۱",
    "2024-06-20 15:30": "دیفرانسیل",
    "2024-06-20 09:00": "فیزیک ۲"
}

def send_reminder():
    """Sends reminders and daily quotes."""
    current_datetime = datetime.datetime.now()
    messagee = "\nزمان برگذاری امتحانات پایانترم\n\n"
    for datetime_str, event in events.items():
        try:
            event_datetime = datetime.datetime.strptime(datetime_str, "%Y-%m-%d %H:%M")
            if event_datetime >= current_datetime:
                time_until_event = event_datetime - current_datetime
                messagee += f"{event} : {time_until_event.days} روز و {time_until_event.seconds // 3600} ساعت دیگر| راس {event_datetime.strftime('%H:%M')} |در تاریخ {event_datetime.strftime('%Y-%m-%d')}\n\n"
        except ValueError as e:
            print(f"Date parsing error: {e}")

    try:
        response = requests.get(URL)
        if response.status_code == 200:
            data = response.json()
            messagee += "\nپا بزن شریف ام‌آی‌تی ایرانه\n\n گنجینه معرفت:\n"
            messagee += data.get('result', {}).get('text', '')
            messagee += "\n"
            messagee += data.get('result', {}).get('person', '')
    except Exception as e:
        print(f"API Request error: {e}")

    try:
        bot.send_message(GROUP_ID, messagee)
    except Exception as e:
        print(f"Error sending message: {e}")

def run_schedule():
    """Runs the schedule loop."""
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    # Schedule the reminder to be sent every 6 hours
    schedule.every(6).hours.do(send_reminder)

    # Start the scheduling logic in a separate thread
    schedule_thread = threading.Thread(target=run_schedule)
    schedule_thread.start()

    # Run the bot polling in the main thread
    print("Bot is polling...")
    bot.polling()
