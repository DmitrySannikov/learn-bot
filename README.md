# English Vocabulary Telegram Bot

A Telegram bot that helps you learn English vocabulary using **spaced repetition** (SM-2 algorithm). Add words with translations and the bot will schedule reviews at optimal intervals.

## Features

- **Add words** — conversational flow: type a word and the bot automatically suggests a translation and example sentence via dictionary lookup; confirm or enter your own; optionally add tags
- **Spaced repetition review** — three quiz modes cycle per session:
  - Multiple choice EN→RU — pick the correct translation from 4 options
  - Type the answer EN→RU — type the translation; fuzzy match forgives small typos; then rate your recall as **Easy / Hard / Wrong** for more accurate scheduling
  - Reverse choice RU→EN — pick the correct English word from 4 options
- **Tag filtering** — assign tags to words (e.g. `business`, `travel`) and review a specific category with `/review business`
- **Word editing** — edit any field of an existing word (word, translation, example, tags) without deleting it
- **Word list** — paginated list with tags shown and one-tap deletion
- **Statistics** — total words, mastered words, due words, accuracy, current streak, and daily goal
- **Grammar lessons** — browse grammar topics organised by CEFR level (B2 available; A2, B1, C1 coming soon); each topic has a full explanation and 20+ exercises tracked with spaced repetition
- **Daily reminders** — opt-in push notifications at a configurable UTC time when you have words due
- **Grammar reminders** — separate daily reminders for grammar review, independently toggled and scheduled
- **Streak tracking** — counts consecutive days you complete a review session
- **Daily goal** — set a target number of words to review per day
- **Persistent sessions** — FSM state is stored in SQLite, so an in-progress review survives a bot restart

## Setup

### 1. Create the virtual environment and install dependencies

```bash
make venv
make install-dev
```

### 2. Configure the bot token

```bash
cp .env.example .env
# Edit .env and paste your BOT_TOKEN from @BotFather
```

### 3. Run

```bash
make run
```

The SQLite database (`vocab.db`) is created automatically on first run. Existing databases are migrated automatically (a `tags` column is added if it does not exist).

## Development commands

| Command | Description |
|---|---|
| `make venv` | Create `.venv` virtual environment |
| `make install` | Install production dependencies |
| `make install-dev` | Install prod + dev dependencies |
| `make run` | Run the bot |
| `make test` | Run the test suite |
| `make lint` | Lint with ruff (auto-fix) |
| `make format` | Format with ruff |
| `make typecheck` | Type-check with mypy |
| `make check` | Run lint + format + typecheck in one go |
| `make pre-commit-install` | Install git pre-commit hooks |
| `make pre-commit` | Run pre-commit hooks on all files |
| `make clean` | Remove `__pycache__`, `.pytest_cache`, etc. |

## Commands

| Command | Description |
|---|---|
| `/start` | Welcome message |
| `/add` | Add a new word (with automatic translation suggestion) |
| `/review [tag]` | Start a review session; optionally filter by tag |
| `/list` | View and delete words |
| `/stats` | Show statistics, streak, and daily goal |
| `/edit` | Edit an existing word |
| `/grammar` | Browse and practise grammar topics by CEFR level |
| `/reminders` | Configure daily vocabulary review reminders |
| `/grammar_reminders` | Configure daily grammar review reminders |
| `/stop_review` | Stop the current review session |
| `/help` | Show help |

## Review modes

Each session cycles through all three modes:

| Mode | Prompt | Input |
|---|---|---|
| Multiple choice (EN→RU) | English word shown | Tap the correct Russian translation |
| Type answer (EN→RU) | English word shown | Type the Russian translation |
| Reverse choice (RU→EN) | Russian translation shown | Tap the correct English word |

After a typed answer you rate your recall — **Easy**, **Hard**, or **Wrong** — which feeds directly into the SM-2 quality score for more accurate interval scheduling.

## How spaced repetition works

After each answer the SM-2 algorithm calculates the next review date:

- **Easy (quality 5)** → interval grows faster
- **Hard (quality 3)** → interval grows slowly
- **Wrong (quality 1)** → resets to 1 day

Typical progression for correct answers: 1d → 6d → ~15d → ~38d…

Words with an interval ≥ 21 days are considered **mastered**.

## Tags

Assign one or more comma-separated tags when adding or editing a word:

```
business, phrasal verbs
```

Then start a filtered session:

```
/review business
```

Use `/list` to see which tags a word has. Run `/stats` or `/list` to discover the tags you've created.

## Grammar lessons

Use `/grammar` to browse grammar topics organised by CEFR level. Each topic includes a full explanation followed by a pool of 20+ exercises. The bot tracks your progress per topic using spaced repetition and reminds you when a topic is due for review.

Use `/grammar_reminders` to enable a separate daily notification for grammar at a configurable UTC time.

## Daily reminders

Use `/reminders` to enable a daily notification at a specific UTC time when vocabulary words are due. Use `/grammar_reminders` for a separate grammar reminder on its own schedule. Both reminders only fire when there is actually something to review.

## Project structure

```
bot.py                      entry point
config.py                   env vars and DB path
database/
  db.py                     schema init and migration
  models.py                 dataclasses + all SQL queries
  storage.py                SQLite-backed FSM storage
handlers/
  core.py                   /start, /help
  add_word/                 /add FSM + dictionary suggestion
    handlers.py
    keyboards.py
    states.py
  review/                   /review, /stop_review FSM
    handlers.py
    keyboards.py
    states.py
  grammar.py                /grammar — topic browser (flat handler)
  grammar/                  grammar exercise FSM
    handlers.py
    keyboards.py
    states.py
  grammar_reminder.py       /grammar_reminders settings
  list_words.py             /list with pagination
  stats.py                  /stats + daily goal setting
  edit_word.py              /edit FSM
  reminder.py               /reminders settings
services/
  srs.py                    SM-2 algorithm
  dictionary.py             MyMemory + Free Dictionary API
  scheduler.py              APScheduler reminder jobs
  reminder_base.py          shared reminder utilities
```
