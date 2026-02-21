from telebot import types

command_kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
command_kb.add(types.KeyboardButton("Create Config"))
command_kb.add(types.KeyboardButton("remaining Tokens"))
command_kb.add(types.KeyboardButton("get expired"))
command_kb.add(types.KeyboardButton("sirejeffishere"))

back_kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
back_kb.add(types.KeyboardButton("Menu"))
