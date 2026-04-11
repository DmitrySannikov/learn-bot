from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

HELP_TEXT = """<b>Команды бота:</b>

/add — добавить новое слово
/review — начать повторение слов
/list — просмотреть и удалить слова
/stats — ваша статистика
/stop_review — остановить текущую сессию повторения
/help — показать эту справку

<b>Как это работает:</b>
Добавляйте слова командой /add. Бот покажет их на повторение через интервалы по алгоритму SM-2: чем лучше вы отвечаете, тем реже слово будет появляться. Слова с интервалом ≥ 21 дня считаются изученными.

<b>Режимы повторения:</b>
• Выбор из вариантов — выберите правильный перевод из 4 вариантов
• Введите ответ — напишите перевод самостоятельно (нечёткое совпадение)"""


@router.message(Command("start"))
async def cmd_start(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "друг"
    await message.answer(
        f"Привет, {name}!\n\n"
        "Я помогу тебе запоминать английские слова с помощью интервального повторения.\n\n"
        + HELP_TEXT
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(HELP_TEXT)
