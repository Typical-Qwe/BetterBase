import config
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

from random import randint
import sqlite3 

bot = telebot.TeleBot(config.API_TOKEN)

def senf_info(bot, message, row):
        
        info = f"""
⚽Name:             {row[0]}
⚽Birth date:       {row[2]}
⚽Position:         {row[6]}
⚽Nationality:      {row[7]}
⚽National team:    {row[18]}


🔻🔻🔻🔻🔻🔻🔻🔻🔻🔻🔻
{row[6]}
"""
        # bot.send_photo(message.chat.id,row[1])
        bot.send_message(message.chat.id, info, reply_markup=add_to_favorite(row[0]))


def add_to_favorite(id):
        markup = InlineKeyboardMarkup()
        markup.row_width = 1
        markup.add(InlineKeyboardButton("Добавить игрока в избранное 🌟", callback_data=f'favorite_{id}'))
        return markup


def main_markup():
  markup = ReplyKeyboardMarkup()
  markup.add(KeyboardButton('/random'))
  return markup


@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data.startswith("favorite"):
        id = call.data[call.data.find("_")+1:]


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, """Hello! You're welcome to the best Soccer-Chat-Bot⚽!
Here you can find information to over 17000 soccer players
Click /random to get random soccer player
Or write the name of the soccer player and I will try to find it!⚽ """, reply_markup=main_markup())

@bot.message_handler(commands=['random'])
def random_player(message):
    con = sqlite3.connect("fifa_players.db")
    with con:
        cur = con.cursor()
        cur.execute(f"SELECT * FROM Players ORDER BY RANDOM() LIMIT 1")
        row = cur.fetchall()[0]
        cur.close()
    senf_info(bot, message, row)

    
@bot.message_handler(func=lambda message: True)
def echo_message(message):

    con = sqlite3.connect("fifa_players.db")
    with con:
        cur = con.cursor()
        cur.execute(f"select * from Players where LOWER(name) = '{message.text.lower()}'")
        row = cur.fetchall()
        if row:
            row = row[0]
            bot.send_message(message.chat.id,"Of course! I know this player")
            senf_info(bot, message, row)
        else:
            bot.send_message(message.chat.id,"I don't know this player")

        cur.close()



bot.infinity_polling()
