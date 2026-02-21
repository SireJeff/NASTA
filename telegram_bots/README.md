# Telegram Bots

This directory contains several Telegram bots for different purposes.

## Bots

### 1. `bot.py` (Cloudflare Manager)
A bot designed to manage Cloudflare DNS configurations and user authentication.
- **Dependencies:** Uses mocked modules for Cloudflare and Excel integration for demonstration purposes.
- **Commands:** `Create Config`, `remaining Tokens`, etc.

### 2. `vpn_bot.py` (VPN & Exam Reminder)
A bot that distributes VPN credentials from an Excel file and sends exam reminders.
- **Features:** Checks user group membership, sends iOS/Android configuration guides.
- **Data:** Expects `ELYAS 5.xlsx` for credentials (mocks if missing).

### 3. `reminder.py` (Simple Reminder)
A lightweight bot for scheduling exam reminders and daily quotes.

## Configuration

Set the following environment variables:
```bash
export TELEGRAM_BOT_TOKEN='your_bot_token'
export CLOUDFLARE_API_KEY='your_cf_key' # for bot.py
```

## Docker

Build and run a specific bot:
```bash
docker build -t telegram-bots .
# Run bot.py (default)
docker run -e TELEGRAM_BOT_TOKEN='token' telegram-bots
# Run reminder.py
docker run -e TELEGRAM_BOT_TOKEN='token' telegram-bots python reminder.py
```
