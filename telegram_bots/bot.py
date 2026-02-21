#!/usr/bin/env python3
"""
Telegram Bot for User Management and Cloudflare Configuration.

This bot allows users to authenticate, create configurations, and manage tokens.
It mocks external dependencies like Cloudflare and Excel integration for demonstration purposes.
"""

import telebot
from telebot import types
import os
import requests
import json
import time
from datetime import timedelta, datetime

# Mock imports or local modules
try:
    from cludflare_configuration import create_cname
    from excel_integration import authenticate_user, remainingtokens, get_and_send_expired_users, delete_expired_users
    from butts import command_kb, back_kb
except ImportError as e:
    print(f"Warning: Missing dependencies. Ensure all modules are present. Error: {e}")
    # Define fallbacks if imports fail (though we created mocks)
    command_kb = types.ReplyKeyboardMarkup()
    back_kb = types.ReplyKeyboardMarkup()
    def authenticate_user(*args): return {'username': 'mock', 'chatid': args[2]}
    def create_cname(*args): pass
    def remainingtokens(*args): pass
    def get_and_send_expired_users(*args): pass
    def delete_expired_users(*args): pass


# Configuration
API_KEY = os.getenv('CLOUDFLARE_API_KEY')
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
CF_API_URL = 'https://api.cloudflare.com/client/v4/zones/'

if not BOT_TOKEN:
    print("Error: TELEGRAM_BOT_TOKEN environment variable not set.")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN)

configs = {}
authenticated_users = {}
command_options = ["Create Config", "remaining Tokens", "get expired", "sirejeffishere"]


@bot.message_handler(commands=['start'])
def handle_start_primary(message):
    """
    Handles the /start command. Initiates authentication.
    """
    bot.send_message(message.chat.id, "Please enter your username.")
    bot.register_next_step_handler(message, handle_username_input)


def handle_username_input(message):
    """
    Handles username input.
    """
    username = message.text
    bot.send_message(message.chat.id, "Please enter your password.")
    bot.register_next_step_handler(message, lambda m: handle_password_input(m, username))


def handle_password_input(message, username):
    """
    Handles password input and authenticates the user.
    """
    password = message.text

    # Authenticate user
    try:
        user_data = authenticate_user(username, password, message.chat.id)
    except Exception as e:
        bot.send_message(message.chat.id, f"Authentication error: {e}")
        return

    if user_data:
        authenticated_users[user_data['username']] = user_data['chatid']
        bot.send_message(message.chat.id, "Authentication successful!")
        configs[message.chat.id] = {}
        handle_menu(message)
    else:
        bot.send_message(message.chat.id, "Authentication failed. Try again.")
        handle_start_primary(message)


def handle_menu(message):
    """
    Displays the main menu if the user is authenticated.
    """
    # Check if user is authenticated (simple check based on previous logic)
    is_authenticated = False
    for user_chat_id in authenticated_users.values():
        if str(user_chat_id) == str(message.chat.id):
            is_authenticated = True
            break

    if not is_authenticated:
        return handle_start_primary(message)

    bot.clear_step_handler(message)
    if message.chat.id in configs:
        configs[message.chat.id].clear()

    bot.send_message(message.chat.id, "Select an option.", reply_markup=command_kb)
    bot.register_next_step_handler(message, handle_message)


@bot.message_handler(func=lambda message: message.text in command_options)
def handle_message(message):
    """
    Handles menu selection.
    """
    text = message.text
    bot.send_message(message.chat.id, f"You selected {text}.")

    try:
        if text == "Create Config":
            bot.send_message(message.chat.id, 'Enter the user\'s first and last name:', reply_markup=back_kb)
            bot.register_next_step_handler(message, handle_name)
        elif text == "remaining Tokens":
            remainingtokens(message)
        elif text == "get expired":
            get_and_send_expired_users(message)
        elif text == "sirejeffishere":
            delete_expired_users(message)
    except Exception as e:
        bot.send_message(message.chat.id, f"Fatal error occurred: {e}\nat {text}")
        handle_menu(message)


def handle_name(message):
    """
    Handles name input for config creation or returns to menu.
    """
    if message.text == "Menu":
        handle_menu(message)
    else:
        bot.send_message(message.chat.id, f"Processing name: {message.text} (Mock functionality)")
        handle_menu(message)


if __name__ == "__main__":
    print("Bot is polling...")
    bot.polling()
