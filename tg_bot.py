import telebot
from bots_config import max_group_id, tg_group_id, tg_bot_token, tmp_dir
from message_sender import send_max_message
import time
import os
import asyncio


bot = telebot.TeleBot(tg_bot_token)


def get_list_of_files(media_group):
    list_of_files = []
    for file in os.listdir(tmp_dir):
        if media_group in file:
            list_of_files.append(f"{tmp_dir}{file}")
    return list_of_files


def save_image(filename, content):
    with open(f"{tmp_dir}{filename}.jpg", 'wb') as new_file:
        new_file.write(content)
    return f"{tmp_dir}{filename}.jpg"


def tg_image_downloader(fileid):
    file_info = bot.get_file(fileid)
    downloaded_file = bot.download_file(file_info.file_path)
    return downloaded_file


@bot.message_handler(content_types=['photo'])
def new_channel_message(message):
    if message.chat.id == tg_group_id:
        if message.content_type == 'photo' and message.caption is not None:
            text = message.caption
            fileid = message.photo[-1].file_id
            downloaded_file = tg_image_downloader(fileid)
            if message.media_group_id is None:
                text = message.caption
                list_of_files = [save_image(fileid, downloaded_file)]
            else:
                save_image(f"{fileid}_{message.media_group_id}", downloaded_file)
                time.sleep(10)
                # Ищем в папке все файлы, которым подставился тег медиагруппы
                list_of_files = get_list_of_files(message.media_group_id)
        elif message.content_type == 'photo' and message.media_group_id is not None:
            fileid = message.photo[-1].file_id
            downloaded_file = tg_image_downloader(fileid)
            save_image(f"{fileid}_{message.media_group_id}", downloaded_file)
            return None

        asyncio.run(send_max_message(chat_id=max_group_id, message=text, attach=list_of_files))


bot.polling()
