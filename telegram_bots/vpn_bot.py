#!/usr/bin/env python3
"""
Telegram Bot for distributing VPN credentials and Exam Reminders.

This bot checks if a user is in a specific group and sends them VPN credentials
from an Excel file. It also sends periodic exam reminders.
"""

import telebot
from telebot import types
from telebot.types import InputMediaPhoto, InputFile
import pandas as pd
import threading
import schedule
import time
import datetime
import requests
import os

# Initialize the Telegram Bot with your API token
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
if not BOT_TOKEN:
    print("Error: TELEGRAM_BOT_TOKEN environment variable not set.")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN)

# Group IDs
ALLOWED_GROUP_ID = -1001788579325  # Replace with your group ID or use env var
REMINDER_GROUP_ID = -1001788579325  # Replace with your reminder group ID or use env var

# Load data from the Excel file
EXCEL_FILE_PATH = 'ELYAS 5.xlsx'
RECEIVED_USERS_FILE_PATH = 'received_users.txt'

# Mock Dataframe creation if file missing
if not os.path.exists(EXCEL_FILE_PATH):
    print(f"Warning: {EXCEL_FILE_PATH} not found. Using mock data.")
    data = {
        'taken': [False, False],
        'USER Names': ['user1', 'user2'],
        'password': ['pass1', 'pass2'],
        'hostname': ['host1.com', 'host2.com']
    }
    df = pd.DataFrame(data)
else:
    df = pd.read_excel(EXCEL_FILE_PATH)

# Load received user IDs from the file
received_user_ids = set()
try:
    with open(RECEIVED_USERS_FILE_PATH, 'r') as file:
        for line in file:
            received_user_ids.add(int(line.strip()))
except FileNotFoundError:
    pass

# Events and URL for reminders
events = {
    "2024-06-11 13:30": "زبان عمومی",
    "2024-06-13 09:00": "ریاضی ۲",
    "2024-06-16 09:00": "فیزیک ۳",
    "2024-06-18 09:00": "ریاضی ۱",
    "2024-06-20 15:30": "دیفرانسیل",
    "2024-06-20 09:00": "فیزیک ۲"
}
URL = "https://api.keybit.ir/hadis"

def is_user_in_group(user_id, group_id):
    """Checks if a user is a member of the specified group."""
    try:
        member = bot.get_chat_member(group_id, user_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception as e:
        print(f"Error checking user membership: {e}")
        return False

def send_media_group_safe(user_id, image_paths, caption=None):
    """Helper to send media group handling missing files."""
    media = []
    opened_files = []

    for index, image_path in enumerate(image_paths):
        if os.path.exists(image_path):
            try:
                file = open(image_path, 'rb')
                opened_files.append(file)
                photo = InputFile(file)
                if index == 0 and caption:
                    media.append(InputMediaPhoto(media=photo, caption=caption))
                else:
                    media.append(InputMediaPhoto(media=photo))
            except Exception as e:
                print(f"Error opening {image_path}: {e}")
        else:
             print(f"File not found: {image_path}")

    if media:
        try:
            bot.send_media_group(chat_id=user_id, media=media)
        except Exception as e:
            print(f"Error sending media group: {e}")

    for f in opened_files:
        f.close()

def send_credentials(user_id):
    """Sends VPN credentials to the user."""
    global df, received_user_ids

    # Check if any credentials available
    available_rows = df[df['taken'] == False]
    if available_rows.empty:
        bot.send_message(user_id, "Sorry, no more credentials available.")
        return

    row = available_rows.iloc[0]
    username = row['USER Names']
    password = row['password']
    hostname = row['hostname']
    port = 38742
    udg = 37300

    message_text = f"""
    {"```نپستر-نت```"}\nRemark: {username}\nSSH Host: `{hostname}` \nUsername: `{username}` \nPassword: `{password}` \nPort: `{port}`\nudgpw port: `{udg}`\n
    {"```NetMod-اندروید/ویندوز```"}\n`ssh://{username}:{password}@{hostname}:{port}/#{username}`\n
    {"```V2box-آیفون```"}\n`ssh://{username}:{password}@{hostname}:{port}#{username}`\n"""

    bot.send_message(user_id, message_text, parse_mode='MarkdownV2')

    # Send iOS images
    ios_images = ["ios/i1.jpg", "ios/i2.jpg", "ios/i3.jpg", "ios/i4.jpg", "ios/5i.jpg"]
    ios_caption = f"""نحوه اتصال با استفاده از کلاینت NapsternetV در ایفون:\n
    ابتدا برنامه را از اپ استور نصب کرده سپس طبق راهنما کانفیگ داده شده را اضافه کنید.\n
    نکته: جهت اضافه کردن کانفیگ به حروف بزرگ و کوچک دقت کنید.\n
    اگر در اتصال دچار مشکل شدید و یا سرعت کاهش پیدا کرد اقدام به قطع و وصل کردن فیلترشکن کنید\n
    لینک دانلود برنامه از اپ استور (https://apps.apple.com/us/app/napsternetv/id1629465476)"""

    send_media_group_safe(user_id, ios_images, ios_caption)

    # Send Android images
    android_images = ["android/a1.jpg", "android/a2.jpg", "android/a3.jpg", "android/a4.jpg", "android/a5.jpg", "android/a6.jpg", "android/a7.jpg"]
    android_caption = f"""نحوه اتصال با استفاده از کلاینت NapsternetV در اندروید:\n
    ابتدا برنامه napsternetV را نصب کنید
    سپس طبق راهنما کانفیگ را اضافه کنید.\n
    نکته: جهت اضافه کردن کانفیگ به حروف بزرگ و کوچک دقت کنید.\n
    اگر در اتصال دچار مشکل شدید و یا سرعت کاهش پیدا کرد اقدام به قطع و وصل کردن فیلترشکن کنید\n
    دانلود از گوگل پلی (https://play.google.com/store/apps/details?id=com.napsternetlabs.napsternetv&hl=de&pli=1)\n
    لینک دانلود مستقیم (https://admin.erfan27.me/admin/NapsternetV_62.0.0.apk)"""

    send_media_group_safe(user_id, android_images, android_caption)

    received_user_ids.add(user_id)

    # Update DataFrame and file only if real file exists
    if os.path.exists(EXCEL_FILE_PATH):
        df.at[row.name, 'taken'] = True
        df.to_excel(EXCEL_FILE_PATH, index=False)

    with open(RECEIVED_USERS_FILE_PATH, 'a') as file:
        file.write(str(user_id) + '\n')

@bot.message_handler(commands=['start'])
def handle_start(message):
    """Handles /start command."""
    user_id = message.from_user.id
    print(f"Chat ID: {ALLOWED_GROUP_ID}\nUser ID: {user_id}")

    if is_user_in_group(user_id, ALLOWED_GROUP_ID):
        if user_id not in received_user_ids:
            send_credentials(user_id)
        else:
            bot.send_message(user_id, "You've already received the message.")
    else:
        bot.send_message(user_id, "You are not a member of the allowed group.")

def send_reminder():
    """Sends exam reminders and daily quotes."""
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
        bot.send_message(REMINDER_GROUP_ID, messagee)
    except Exception as e:
        print(f"Error sending reminder: {e}")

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
    bot.polling(none_stop=True)
