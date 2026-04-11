"""Background scheduler for daily review reminders.

Uses APScheduler's AsyncIOScheduler to fire a job every minute that checks
which users have reminders due at the current UTC time and sends them a message
if they also have words due for review.
"""

from __future__ import annotations

import logging
from datetime import datetime, timezone

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from aiogram import Bot

from database.models import (
    count_due_grammar_topics,
    get_due_words,
    get_users_with_grammar_reminders_due,
    get_users_with_reminders_due,
)

logger = logging.getLogger(__name__)

_scheduler: AsyncIOScheduler | None = None


async def _send_reminders(bot: Bot) -> None:
    now_utc = datetime.now(timezone.utc)
    current_hhmm = now_utc.strftime("%H:%M")

    user_ids = await get_users_with_reminders_due(current_hhmm)
    if not user_ids:
        return

    for user_id in user_ids:
        try:
            due_words = await get_due_words(user_id, limit=100)
            if not due_words:
                continue
            due_count = len(due_words)
            await bot.send_message(
                user_id,
                f"⏰ <b>Reminder!</b>\n\n"
                f"You have <b>{due_count}</b> word{'s' if due_count != 1 else ''} due for review.\n\n"
                "Use /review to start your session.",
                parse_mode="HTML",
            )
        except Exception as exc:
            logger.warning("Failed to send reminder to user %s: %s", user_id, exc)


async def _send_grammar_reminders(bot: Bot) -> None:
    now_utc = datetime.now(timezone.utc)
    current_hhmm = now_utc.strftime("%H:%M")

    user_ids = await get_users_with_grammar_reminders_due(current_hhmm)
    if not user_ids:
        return

    for user_id in user_ids:
        try:
            due_count = await count_due_grammar_topics(user_id)
            if not due_count:
                continue
            await bot.send_message(
                user_id,
                f"📚 <b>Grammar reminder!</b>\n\n"
                f"You have <b>{due_count}</b> grammar topic{'s' if due_count != 1 else ''} due for review.\n\n"
                "Use /grammar to start practising.",
                parse_mode="HTML",
            )
        except Exception as exc:
            logger.warning("Failed to send grammar reminder to user %s: %s", user_id, exc)


def start_scheduler(bot: Bot) -> AsyncIOScheduler:
    global _scheduler
    _scheduler = AsyncIOScheduler()
    _scheduler.add_job(
        _send_reminders,
        trigger="cron",
        minute="*",
        kwargs={"bot": bot},
        id="daily_reminders",
        replace_existing=True,
        misfire_grace_time=30,
    )
    _scheduler.add_job(
        _send_grammar_reminders,
        trigger="cron",
        minute="*",
        kwargs={"bot": bot},
        id="grammar_reminders",
        replace_existing=True,
        misfire_grace_time=30,
    )
    _scheduler.start()
    logger.info("Reminder scheduler started.")
    return _scheduler


def stop_scheduler() -> None:
    global _scheduler
    if _scheduler and _scheduler.running:
        _scheduler.shutdown(wait=False)
        logger.info("Reminder scheduler stopped.")
