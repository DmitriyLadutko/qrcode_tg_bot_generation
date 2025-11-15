from typing import Optional
from io import BytesIO

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message, BufferedInputFile

from qrcode_tg_bot_generation.utils.qrcode_generator import generate_qr_bytes
from qrcode_tg_bot_generation.config import config


class QRHandlers:

    def __init__(self, router: Router):
        self.router = router

        # Handlers
        router.message.register(self.cmd_start, Command(commands=["start"]))
        router.message.register(self.cmd_help, Command(commands=["help"]))
        router.message.register(self.cmd_qr, Command(commands=["qr"]))
        router.message.register(self.any_text)

    async def cmd_start(self, message: Message):
        await message.answer(
            "Привет! Я бот для генерации QR-кодов.\n"
            "Отправь мне текст или команду /qr <текст> и я пришлю QR.\n"
            "Пример: /qr https://example.com"
        )

    async def cmd_help(self, message: Message):
        await message.answer(
            "Использование:\n"
            "/qr <текст> — сгенерировать QR по тексту.\n"
            "Или просто отправь текст сообщением.\n\n"
            "Поддерживаемые опции (пока что по-умолчанию): PNG, размер по-умолчанию."
        )

    async def cmd_qr(self, message: Message):
        # извлекаем аргументы после команды
        args = (message.text or "").partition(" ")[2].strip()
        if not args:
            await message.reply("Пожалуйста, укажи текст после /qr")
            return
        await self._handle_qr_generation(message, args)

    async def any_text(self, message: Message):
        text = (message.text or "").strip()
        if not text:
            return
        if len(text) > config.max_text_length:
            await message.reply(f"Текст слишком длинный (макс {config.max_text_length} символов).")
            return
        await self._handle_qr_generation(message, text)

    async def _handle_qr_generation(self, message: Message, text: str, fmt: Optional[str] = "PNG"):
        try:
            bio: BytesIO = generate_qr_bytes(text, box_size=10, border=4, error="M", fmt=fmt)
            bio.seek(0)
            file_bytes = bio.getvalue()
            input_file = BufferedInputFile(file_bytes, filename=f"qr.{fmt.lower()}")
            await message.answer_document(input_file, caption="Готово ✅")
        except Exception as e:
            await message.reply("Не удалось сгенерировать QR: " + str(e))
