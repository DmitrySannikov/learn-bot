import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.types import BotCommand

from config import BOT_TOKEN
from database.db import init_db
from database.storage import SqliteStorage
from handlers import (
    add_word,
    core,
    edit_word,
    grammar,
    grammar_reminder,
    list_words,
    reminder,
    review,
    stats,
)
from services.scheduler import start_scheduler, stop_scheduler

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


async def set_bot_commands(bot: Bot) -> None:
    commands = [
        BotCommand(command="add", description="Add a new word"),
        BotCommand(command="review", description="Start a review session"),
        BotCommand(command="list", description="View your word list"),
        BotCommand(command="stats", description="Your statistics"),
        BotCommand(command="edit", description="Edit an existing word"),
        BotCommand(command="reminders", description="Configure daily reminders"),
        BotCommand(command="grammar_reminders", description="Configure grammar reminders"),
        BotCommand(command="stop_review", description="Stop current review session"),
        BotCommand(command="grammar", description="Learn grammar by level"),
        BotCommand(command="help", description="Show help"),
    ]
    await bot.set_my_commands(commands)


async def main() -> None:
    await init_db()

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=SqliteStorage())

    # Pure-command routers first so their handlers always win over FSM-state handlers
    dp.include_router(core.router)  # /start, /help
    dp.include_router(list_words.router)  # /list
    dp.include_router(stats.router)  # /stats
    dp.include_router(reminder.router)  # /reminders
    dp.include_router(grammar_reminder.router)  # /grammar_reminders
    dp.include_router(grammar.router)  # /grammar + FSM
    dp.include_router(add_word.router)  # /add + FSM
    dp.include_router(edit_word.router)  # /edit + FSM
    dp.include_router(review.router)  # /review, /stop_review + FSM

    await set_bot_commands(bot)

    start_scheduler(bot)

    logger.info("Bot started. Polling…")

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        stop_scheduler()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
