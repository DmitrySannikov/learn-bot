---
name: refactor-handlers
description: >-
  Refactor large aiogram handler files into maintainable sub-packages by
  separating FSM states, keyboard builders, and handler logic into dedicated
  modules. Use when a handler file exceeds ~200 lines, mixes FSM states,
  inline keyboards, and handler functions in one file, or when the user asks to
  split, refactor, or organise handler files.
---

# Refactor Aiogram Handler Files

## When to apply

Split a handler file into a sub-package when it:
- Exceeds ~200 lines
- Defines FSM states, keyboard builders, AND handler logic in one file
- Contains helper functions that belong together logically but push the file length up

## Target structure

Turn `handlers/feature.py` into a sub-package:

```
handlers/feature/
  __init__.py   # re-exports router — keeps bot.py unchanged
  states.py     # StatesGroup only
  keyboards.py  # keyboard builder functions
  handlers.py   # Router definition + all @router decorated handlers
```

## Step-by-step

### 1. Create the directory

```
handlers/feature/
```

### 2. states.py — move the StatesGroup

```python
from aiogram.fsm.state import State, StatesGroup

class FeatureStates(StatesGroup):
    step_one = State()
    step_two = State()
```

No other imports needed.

### 3. keyboards.py — move keyboard builders

```python
from __future__ import annotations
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def some_keyboard(...) -> InlineKeyboardMarkup:
    ...
```

Drop the leading `_` from private helper names — they are now the module's public API imported by `handlers.py`.

If a keyboard builder calls the DB (async), import from `database.models` here directly.

### 4. handlers.py — move handler logic

```python
from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message

from handlers.feature.keyboards import some_keyboard
from handlers.feature.states import FeatureStates

router = Router()

@router.message(Command("feature"))
async def cmd_feature(message: Message, state: FSMContext) -> None:
    ...
```

Key rules:
- Define `router` here, not in `__init__.py`.
- Import states and keyboards from sibling modules, not from `__init__.py`.
- Internal helper functions (`_send_question`, `_advance_queue`, etc.) stay in `handlers.py`.

### 5. __init__.py — re-export router

```python
from handlers.feature.handlers import router

__all__ = ["router"]
```

This keeps `bot.py` completely unchanged:
```python
from handlers import feature   # still works
dp.include_router(feature.router)
```

### 6. Delete the old flat file

```bash
rm handlers/feature.py
```

### 7. Update states/__init__.py (if it exists)

Add a re-export so callers can do `from states import FeatureStates`:

```python
from handlers.feature.states import FeatureStates
```

## Shared keyboard utilities

Put keyboard builders that are used across multiple handlers in `keyboards/common.py`:

```python
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def back_button(text: str, callback_data: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text=text, callback_data=callback_data)]]
    )
```

## Deduplicating nearly-identical handlers

When two handler files share logic (e.g. two reminder handlers with the same FSM pattern), extract the shared part to `services/`:

```python
# services/reminder_base.py
def parse_hhmm(text: str) -> str | None:
    parts = text.strip().split(":")
    if (len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit()
            and 0 <= int(parts[0]) <= 23 and 0 <= int(parts[1]) <= 59):
        return f"{int(parts[0]):02d}:{int(parts[1]):02d}"
    return None
```

Each handler file then imports and calls this instead of duplicating the logic.

## Verification checklist

After the split:
- [ ] `python -c "from handlers import feature; print(feature.router)"` prints a Router object
- [ ] No circular imports (`python -c "import bot"` succeeds)
- [ ] `bot.py` is unchanged (no new imports or `include_router` calls)
- [ ] Linter reports no errors in the new files
- [ ] All callback data prefixes and FSM state names are identical to the original
