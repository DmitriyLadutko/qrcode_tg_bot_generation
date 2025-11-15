import time
from aiogram import BaseMiddleware
from aiogram.types import TelegramObject

class SimpleRateLimitMiddleware(BaseMiddleware):
    def __init__(self, limit_seconds: int = 2):
        super().__init__()
        self.limit = limit_seconds
        self.users = {}  # in-memory {user_id: last_ts}

    async def __call__(self, handler, event: TelegramObject, data: dict):
        user = None
        # try extract user id
        if hasattr(event, "from_user") and event.from_user:
            user = event.from_user.id
        if user:
            now = time.time()
            last = self.users.get(user, 0)
            if now - last < self.limit:
                # drop: simply ignore
                return
            self.users[user] = now
        return await handler(event, data)
