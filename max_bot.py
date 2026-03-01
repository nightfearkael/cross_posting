import asyncio
import logging

from maxapi import Bot, Dispatcher, F
from bots_config import max_bot_token, max_group_id, tg_group_id, tmp_dir
from maxapi.types import MessageCreated
from message_sender import send_tg_message
import requests


logging.basicConfig(level=logging.DEBUG)

bot = Bot(token=max_bot_token)
dp = Dispatcher()


@dp.message_created(F.chat.chat_id == max_group_id)
async def start_message(event: MessageCreated):
    attachment_files = []
    for attach in event.message.body.attachments:
        match attach.type:
            case 'image':
                file_name = f'{attach.payload.token[0:15]}.riff'
            case _:
                file_name = None
        if file_name:
            file_name = file_name.replace('/', '_')
            file_data = requests.get(url=attach.payload.url)
            with open(f"{tmp_dir}{file_name}", 'wb') as new_file:
                new_file.write(file_data.content)
            attachment_files.append(file_name)

    send_tg_message(message=event.message.body.text, attach=attachment_files, chat_id=tg_group_id)


async def main():
    await dp.start_polling(bot, skip_updates=True)


if __name__ == '__main__':
    asyncio.run(main())
