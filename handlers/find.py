from itertools import batched

from fearModule import Command, Module
from pyrogram import Client
from pyrogram.enums import ParseMode
from pyrogram.types import Message

from .utils.cells import get_similar_numbers

command = Command.user(
    "ppf", "Сгенерировать ячейки с похожими числами", usage="[Ячейка]"
)

max_command = Command.user("ppmax", "Указать максимальную ячейку", usage="[Ячейка]")

MAX_CELL = 1000


@command.on_message(me_only=True)
async def finder_handler(client: Client, message: Message) -> None:
    client = Module.castUser(client)

    if not message.chat or not message.chat.id:
        return

    args = message.text.split(" ", maxsplit=1) if message.text else []
    num = args[-1]

    if not num.isdigit():
        await message.edit(
            "**Введите ячейку числовым значением: .ppf 123**",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    if len(num) >= 5:
        await message.edit(
            "**Слишком длинное число**",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    guesses = sorted(get_similar_numbers(num, MAX_CELL), key=int)

    text = f"**Возможные ячейки для {num}:**\n"
    for batch in batched(guesses, 3):
        text += f"- {', '.join(batch)}\n"

    await message.edit(text, parse_mode=ParseMode.MARKDOWN)


@max_command.on_message(me_only=True)
async def maxcell_handler(client: Client, message: Message) -> None:
    global MAX_CELL
    client = Module.castUser(client)

    if not message.chat or not message.chat.id:
        return

    args = message.text.split(" ", maxsplit=1) if message.text else []
    num = args[-1]

    if not num.isdigit():
        await message.edit(
            "**Введите ячейку числовым значением: .ppf 123**",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    if len(num) >= 5:
        await message.edit(
            "**Слишком длинное число**",
            parse_mode=ParseMode.MARKDOWN,
        )
        return

    MAX_CELL = int(num)

    await message.edit(
        f"Изменили максимальный поиск до {MAX_CELL} ячейки",
        parse_mode=ParseMode.MARKDOWN,
    )
