import telebot
from telebot import types

import os

#TOKEN = os.getenv("TOKEN")
#ADMIN_ID = int(os.getenv("ADMIN_ID"))

TOKEN = '8769619534:AAEsx4QrUMZyI30PByWAPoxee6tkHJ5y18w'
ADMIN_ID = 903321729  # ID-ul tău

bot = telebot.TeleBot(TOKEN)

user_data = {}

# START
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn = types.KeyboardButton("🛒 Vezi ceasuri")
    markup.add(btn)

    bot.send_message(message.chat.id, 
        "Bine ai venit la magazinul nostru de ceasuri ⌚🔥\nAlege o opțiune:",
        reply_markup=markup
    )

# LISTA CEASURI
@bot.message_handler(func=lambda m: m.text == "🛒 Vezi ceasuri")
def show_watches(message):
    markup = types.InlineKeyboardMarkup()

    markup.add(types.InlineKeyboardButton("⌚ Casio", callback_data="Casio"))

    bot.send_message(message.chat.id, "Alege modelul dorit:", reply_markup=markup)

# SELECTARE MODEL
@bot.callback_query_handler(func=lambda call: True)
def select_watch(call):
    user_data[call.message.chat.id] = {}
    user_data[call.message.chat.id]['watch'] = call.data

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    contact_btn = types.KeyboardButton("📞 Trimite numărul", request_contact=True)
    markup.add(contact_btn)

    bot.send_message(call.message.chat.id, 
        f"Ai ales: {call.data} ⌚\nTrimite numărul tău pentru comandă:",
        reply_markup=markup
    )

# PRIMIRE TELEFON
@bot.message_handler(content_types=['contact'])
def get_contact(message):
    chat_id = message.chat.id
    user_data[chat_id]['phone'] = message.contact.phone_number
    user_data[chat_id]['name'] = message.from_user.first_name

    data = user_data[chat_id]

    # mesaj admin
    admin_msg = f"""
🛒 COMANDĂ NOUĂ

👤 Nume: {data['name']}
📞 Telefon: {data['phone']}
⌚ Model: {data['watch']}
"""

    bot.send_message(ADMIN_ID, admin_msg)

    bot.send_message(chat_id, "✅ Comanda a fost trimisă! Te vom contacta curând.")

bot.polling(none_stop=True)