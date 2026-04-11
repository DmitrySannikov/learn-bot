import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand

from config import BOT_TOKEN
from database.db import init_db
from handlers import add_word, core, list_words, review, stats

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    stream=sys.stdout,
)
logger = logging.getLogger(__name__)


async def set_bot_commands(bot: Bot) -> None:
    commands = [
        BotCommand(command="add", description="Добавить новое слово"),
        BotCommand(command="review", description="Повторить слова"),
        BotCommand(command="list", description="Список слов"),
        BotCommand(command="stats", description="Статистика"),
        BotCommand(command="stop_review", description="Остановить повторение"),
        BotCommand(command="help", description="Помощь"),
    ]
    await bot.set_my_commands(commands)


async def main() -> None:
    await init_db()

    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=MemoryStorage())

    # Pure-command routers are included first so their handlers always win
    # over FSM-state handlers in routers included later, regardless of user state.
    dp.include_router(core.router)        # /start, /help
    dp.include_router(list_words.router)  # /list
    dp.include_router(stats.router)       # /stats
    dp.include_router(add_word.router)    # /add + FSM
    dp.include_router(review.router)      # /review, /stop_review + FSM

    await set_bot_commands(bot)
    logger.info("Bot started. Polling…")

    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
