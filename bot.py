import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand

from app.config import load_config
from app.database import Database
from app.handlers.admin import router as admin_router
from app.handlers.common import router as common_router
from app.handlers.game import router as game_router


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    config = load_config()
    db = Database(config.db_path)
    db.init()

    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()
    dp["config"] = config
    dp["db"] = db

    dp.include_router(admin_router)
    dp.include_router(game_router)
    dp.include_router(common_router)

    await bot.set_my_commands(
        [
            BotCommand(command="start", description="Open the casino"),
            BotCommand(command="profile", description="Profile and balance"),
            BotCommand(command="games", description="Games"),
            BotCommand(command="daily", description="Daily bonus"),
            BotCommand(command="leaderboard", description="Leaderboard"),
            BotCommand(command="support", description="Support"),
            BotCommand(command="language", description="Change language"),
        ]
    )

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())

