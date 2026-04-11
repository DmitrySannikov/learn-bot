"""List and delete words handler."""

from __future__ import annotations

from aiogram import F, Router
from aiogram.filters import Command
from aiogram.types import (
    CallbackQuery,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    Message,
)

from database.models import count_words, delete_word, get_all_words

router = Router()

PAGE_SIZE = 8


def _interval_label(days: int) -> str:
    if days == 0:
        return "новое"
    if days < 7:
        return f"{days}д"
    if days < 21:
        return f"{days // 7}нед"
    return "изучено"


def _list_markup(
    words_page: list,
    offset: int,
    total: int,
) -> InlineKeyboardMarkup:
    rows: list[list[InlineKeyboardButton]] = []

    for w in words_page:
        label = f"{w.word} — {w.translation} [{_interval_label(w.interval_days)}]"
        rows.append(
            [InlineKeyboardButton(text=f"❌ {label}", callback_data=f"del:{w.id}")]
        )

    nav: list[InlineKeyboardButton] = []
    if offset > 0:
        nav.append(InlineKeyboardButton(text="◀️ Назад", callback_data=f"list:{offset - PAGE_SIZE}"))
    if offset + PAGE_SIZE < total:
        nav.append(InlineKeyboardButton(text="Вперёд ▶️", callback_data=f"list:{offset + PAGE_SIZE}"))
    if nav:
        rows.append(nav)

    return InlineKeyboardMarkup(inline_keyboard=rows)


async def _send_list(
    target: Message | CallbackQuery,
    user_id: int,
    offset: int,
) -> None:
    total = await count_words(user_id)

    if total == 0:
        text = "Список слов пуст.\n\nДобавьте слова командой /add."
        if isinstance(target, Message):
            await target.answer(text)
        else:
            await target.message.edit_text(text)  # type: ignore[union-attr]
        return

    page = await get_all_words(user_id, offset=offset, limit=PAGE_SIZE)
    start = offset + 1
    end = offset + len(page)

    header = f"<b>Ваши слова</b> ({start}–{end} из {total})\n\nНажмите на слово, чтобы удалить его:"
    markup = _list_markup(page, offset, total)

    if isinstance(target, Message):
        await target.answer(header, parse_mode="HTML", reply_markup=markup)
    else:
        await target.message.edit_text(  # type: ignore[union-attr]
            header, parse_mode="HTML", reply_markup=markup
        )


# ── /list command ─────────────────────────────────────────────────────────────


@router.message(Command("list"))
async def cmd_list(message: Message) -> None:
    await _send_list(message, message.from_user.id, offset=0)  # type: ignore[union-attr]


# ── Pagination ────────────────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("list:"))
async def handle_pagination(cq: CallbackQuery) -> None:
    await cq.answer()
    offset = int(cq.data.split(":")[1])  # type: ignore[union-attr]
    await _send_list(cq, cq.from_user.id, offset=offset)


# ── Delete ────────────────────────────────────────────────────────────────────


@router.callback_query(F.data.startswith("del:"))
async def handle_delete(cq: CallbackQuery) -> None:
    word_id = int(cq.data.split(":")[1])  # type: ignore[union-attr]
    user_id = cq.from_user.id
    deleted = await delete_word(word_id, user_id)

    await cq.answer("Удалено." if deleted else "Слово не найдено.")

    # Refresh list from the beginning
    await _send_list(cq, user_id, offset=0)
