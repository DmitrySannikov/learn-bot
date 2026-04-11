from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from database.models import get_stats

router = Router()


@router.message(Command("stats"))
async def cmd_stats(message: Message) -> None:
    user_id = message.from_user.id  # type: ignore[union-attr]
    s = await get_stats(user_id)

    total: int = s["total"]
    due: int = s["due"]
    mastered: int = s["mastered"]
    correct: int = s["correct"]
    incorrect: int = s["incorrect"]
    answered = correct + incorrect
    accuracy = round(correct / answered * 100) if answered else 0

    learning = total - mastered

    lines = [
        "<b>Ваша статистика</b>",
        "",
        f"Всего слов:        <b>{total}</b>",
        f"Изучено (≥21 д.):  <b>{mastered}</b>",
        f"В процессе:        <b>{learning}</b>",
        f"Ожидают повторения:<b>{due}</b>",
        "",
        f"Всего ответов:     <b>{answered}</b>",
        f"Правильных:        <b>{correct}</b>",
        f"Неправильных:      <b>{incorrect}</b>",
        f"Точность:          <b>{accuracy}%</b>",
    ]

    if due > 0:
        lines += ["", f"У вас {due} слов(а) готово к повторению. /review"]
    elif total == 0:
        lines += ["", "Добавьте первое слово командой /add!"]
    else:
        lines += ["", "Отличная работа, всё повторено на сегодня!"]

    await message.answer("\n".join(lines), parse_mode="HTML")
