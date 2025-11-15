from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

@dataclass
class Config:
    telegram_token: str = os.getenv("TELEGRAM_BOT_TOKEN", "")
    max_text_length: int = int(os.getenv("MAX_TEXT_LENGTH", "2000"))
    rate_limit_seconds: int = int(os.getenv("RATE_LIMIT_SECONDS", "2"))

config = Config()
