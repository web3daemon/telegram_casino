# TelegramCasino

Toy Telegram casino bot on `aiogram 3` with:

- bilingual UI: English / Russian
- onboarding with disclaimer
- profile, leaderboard, daily bonus, support
- two animated games: dice higher/lower and darts rush
- admin tools in bot and CLI
- SQLite storage
- aiogram 3 routers, FSM states, typed callback data, chat actions

## Setup

1. Create a virtual environment.
2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create `.env` from `.env.example` and fill `BOT_TOKEN`.
4. Run the bot:

```powershell
python bot.py
```

## CLI admin examples

```powershell
python admin.py add-balance 123456789 500
python admin.py take-balance 123456789 100
python admin.py ban 123456789
python admin.py unban 123456789
python admin.py userinfo 123456789
python admin.py history 123456789 --limit 20
```

## Hidden bot admin commands

- `/add_balance <telegram_id> <amount> [reason]`
- `/take_balance <telegram_id> <amount> [reason]`
- `/ban <telegram_id>`
- `/unban <telegram_id>`
- `/userinfo <telegram_id>`
- `/userhistory <telegram_id> [limit]`
