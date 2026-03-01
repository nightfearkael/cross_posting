from maxapi import Bot
from bots_config import max_bot_token, tg_bot_token, tmp_dir
from maxapi.types import InputMedia
import telebot
from telebot.types import InputMediaPhoto


async def send_max_message(chat_id, message, attach=None):
    max_bot = Bot(token=max_bot_token)
    input_files = []
    for file_name in attach:
        input_files.append(InputMedia(f"{file_name}"))
    await max_bot.send_message(chat_id=chat_id, text=message, attachments=input_files)
    await max_bot.close_session()


def send_tg_message(chat_id, message, attach=None):
    bot = telebot.TeleBot(tg_bot_token)
    input_files = []
    if attach:
        for file in attach:
            if file == attach[0]:
                input_files.append(InputMediaPhoto(open(f"{tmp_dir}{file}", 'rb'), caption=message))
            else:
                input_files.append(InputMediaPhoto(open(f"{tmp_dir}{file}", 'rb')))
        bot.send_media_group(chat_id=chat_id, media=input_files)

