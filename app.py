import asyncio
from aiogram import Bot, Dispatcher, Router
from qrcode_tg_bot_generation.config import config
from qrcode_tg_bot_generation.handlers.qr import QRHandlers
from qrcode_tg_bot_generation.middlewares.rate_limit import SimpleRateLimitMiddleware

async def main():
    if not config.telegram_token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN не задан в окружении")
    bot = Bot(token=config.telegram_token)
    dp = Dispatcher()
    router = Router()
    QRHandlers(router)
    dp.message.middleware(SimpleRateLimitMiddleware(config.rate_limit_seconds))
    dp.include_router(router)
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
