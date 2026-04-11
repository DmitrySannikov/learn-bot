from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

HELP_TEXT = """<b>Bot commands:</b>

/add — add a new word
/review [tag] — start a review session (optional tag filter)
/list — view and delete words
/stats — your statistics
/edit — edit an existing word
/grammar — learn grammar by CEFR level
/reminders — configure daily review reminders
/stop_review — stop the current session
/help — show this help

<b>How it works:</b>
Add words with /add. The bot will schedule them for review using the SM-2 spaced repetition algorithm: the better you answer, the less frequently a word appears. Words with an interval ≥ 21 days are considered mastered.

<b>Review modes:</b>
• Multiple choice (EN→RU) — pick the correct translation from 4 options
• Type answer (EN→RU) — type the translation; then rate your recall as Easy / Hard / Wrong
• Reverse (RU→EN) — pick the correct English word from 4 options

<b>Grammar lessons:</b>
Use /grammar to browse grammar topics by level (B2 available now; A2, B1, C1 coming soon).
Each topic has a full explanation and a pool of 20+ exercises. The bot tracks your progress with spaced repetition and reminds you when a topic is due for review.

<b>Tags:</b>
Assign tags when adding a word (e.g. <i>business, travel</i>).
Use <code>/review business</code> to review only words in that category."""


@router.message(Command("start"))
async def cmd_start(message: Message) -> None:
    name = message.from_user.first_name if message.from_user else "there"
    await message.answer(
        f"Hi, {name}!\n\n"
        "I'll help you memorise English vocabulary using spaced repetition.\n\n"
        + HELP_TEXT
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(HELP_TEXT)
