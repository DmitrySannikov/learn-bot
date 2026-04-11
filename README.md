# English Vocabulary Telegram Bot

A Telegram bot that helps you learn English vocabulary using **spaced repetition** (SM-2 algorithm). Add words with Russian translations and the bot will schedule reviews at optimal intervals.

## Features

- **Add words** — conversational FSM flow: English word → Russian translation → optional example sentence
- **Spaced repetition review** — two quiz modes per session:
  - Multiple choice (pick the correct Russian translation from 4 options)
  - Type the answer (fuzzy match, so small typos are forgiven)
- **Word list** — paginated list with one-tap deletion
- **Statistics** — total words, mastered words, due words, accuracy

## Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the bot token

```bash
cp .env.example .env
# Edit .env and paste your BOT_TOKEN from @BotFather
```

### 4. Run

```bash
python bot.py
```

> **Note:** always activate the virtual environment first (`source .venv/bin/activate`) before running the bot.

The SQLite database (`vocab.db`) is created automatically on first run.

## Commands

| Command | Description |
|---|---|
| `/start` | Welcome message |
| `/add` | Add a new word |
| `/review` | Start a review session |
| `/list` | View and delete words |
| `/stats` | Show your statistics |
| `/stop_review` | Stop the current session |
| `/help` | Show help |

## How spaced repetition works

After each answer the SM-2 algorithm calculates the next review date:

- **Correct** → interval grows: 1d → 6d → ~15d → ~38d…
- **Wrong** → resets to 1 day

Words with an interval ≥ 21 days are considered **mastered**.
