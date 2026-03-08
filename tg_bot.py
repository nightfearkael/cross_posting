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


def save_video(filename, content):
    with open(f"{tmp_dir}{filename}.mp4", 'wb') as new_file:
        new_file.write(content)
    return f"{tmp_dir}{filename}.mp4"


def tg_image_downloader(fileid):
    file_info = bot.get_file(fileid)
    downloaded_file = bot.download_file(file_info.file_path)
    return downloaded_file


@bot.message_handler(content_types=['photo', 'video'])
def new_channel_message(message):
    if message.chat.id == tg_group_id:
        match message.content_type:
            case 'photo':
                fileid = message.photo[-1].file_id
                downloaded_file = tg_image_downloader(fileid)

                if message.media_group_id is not None:
                    save_image(f"{fileid}_{message.media_group_id}", downloaded_file)
                    if message.caption is not None:
                        text = message.caption
                        time.sleep(10)
                        list_of_files = get_list_of_files(message.media_group_id)
                    else:
                        return None
                else:
                    text = message.caption
                    list_of_files = [save_image(fileid, downloaded_file)]

            case 'video':
                fileid = message.video.file_id
                downloaded_file = tg_image_downloader(fileid)

                if message.media_group_id is not None:
                    save_video(f"{fileid}_{message.media_group_id}", downloaded_file)
                    if message.caption is not None:
                        text = message.caption
                        time.sleep(10)
                        list_of_files = get_list_of_files(message.media_group_id)
                    else:
                        return None
                else:
                    text = message.caption
                    list_of_files = [save_video(fileid, downloaded_file)]

        asyncio.run(send_max_message(chat_id=max_group_id, message=text, attach=list_of_files))



bot.polling()
