import os
from dataclasses import dataclass

from dotenv import load_dotenv


@dataclass(slots=True)
class Config:
    bot_token: str
    admin_ids: set[int]
    db_path: str
    default_language: str
    welcome_bonus: int
    daily_bonus: int
    game_cooldown_seconds: int


def load_config(require_token: bool = True) -> Config:
    load_dotenv()

    bot_token = os.getenv("BOT_TOKEN", "").strip()
    if require_token and not bot_token:
        raise RuntimeError("BOT_TOKEN is not set")

    admin_ids_raw = os.getenv("ADMIN_IDS", "")
    admin_ids = {
        int(item.strip())
        for item in admin_ids_raw.split(",")
        if item.strip()
    }

    return Config(
        bot_token=bot_token,
        admin_ids=admin_ids,
        db_path=os.getenv("DB_PATH", "casino.sqlite3"),
        default_language=os.getenv("DEFAULT_LANGUAGE", "en"),
        welcome_bonus=int(os.getenv("WELCOME_BONUS", "300")),
        daily_bonus=int(os.getenv("DAILY_BONUS", "250")),
        game_cooldown_seconds=int(os.getenv("GAME_COOLDOWN_SECONDS", "2")),
    )
