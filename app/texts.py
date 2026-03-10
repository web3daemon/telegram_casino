TEXTS = {
    "en": {
        "menu_profile": "Profile",
        "menu_games": "Games",
        "menu_daily": "Daily",
        "menu_leaderboard": "Top",
        "menu_support": "Support",
        "menu_language": "Language",
        "menu_history": "History",
        "menu_accept_rules": "Enter Casino",
        "menu_back": "Back",
        "menu_cancel": "Cancel",
        "menu_open_games": "Open games",
        "menu_open_profile": "Back to lobby",
        "menu_open_history": "Open history",
        "menu_open_support": "Contact support",
        "menu_open_daily": "Claim daily",
        "menu_open_leaderboard": "View top",
        "menu_open_language": "Change language",
        "menu_play_again": "Play again",
        "menu_change_bet": "Change bet",
        "menu_english": "English",
        "menu_russian": "Russian",
        "menu_dice_high": "Higher 4-6",
        "menu_dice_low": "Lower 1-3",
        "menu_dart_safe": "Safe zone x2",
        "menu_dart_bull": "Bullseye x5",
        "game_dice_title": "Dice High / Low",
        "game_darts_title": "Darts Rush",
        "brand_title": "Frisbucks Casino",
        "brand_tagline": "Premium arcade lounge inside Telegram",
        "welcome_rules": (
            "<b>Frisbucks Casino</b>\n"
            "<blockquote>This is a free social casino. No real-money deposits, withdrawals, or payments.</blockquote>\n"
            "Accept the rules to receive your <b>{amount} Frisbucks</b> welcome stack and unlock the lounge."
        ),
        "welcome_ready": (
            "<b>Access granted</b>\n"
            "Welcome to the lounge. Your starter stack: <b>{amount} Frisbucks</b>."
        ),
        "profile_card": (
            "<b>{title}</b>\n"
            "{tagline}\n\n"
            "<b>{display_name}</b>\n"
            "ID: <code>{telegram_id}</code>\n"
            "Balance: <b>{balance}</b> Frisbucks\n"
            "Status: <b>{status}</b>\n\n"
            "Played: <b>{games_played}</b>\n"
            "W/L: <b>{wins}</b>/<b>{losses}</b>\n"
            "Wagered: <b>{total_wagered}</b>\n"
            "Won: <b>{total_won}</b>"
        ),
        "status_active": "Active",
        "status_banned": "Games locked",
        "games_hub": (
            "<b>Game Lounge</b>\n"
            "Pick a table:\n\n"
            "1. <b>Dice High / Low</b>\n"
            "Classic 50/50 prediction with a clean <b>x2 payout</b>.\n\n"
            "2. <b>Darts Rush</b>\n"
            "Aim for the board: <b>safe zone x2</b> or go for <b>bullseye x5</b>."
        ),
        "dice_intro": (
            "<b>Dice High / Low</b>\n"
            "Bet first, then call the roll.\n\n"
            "Higher wins on <b>4, 5, 6</b>\n"
            "Lower wins on <b>1, 2, 3</b>\n"
            "Payout: <b>x2</b>\n\n"
            "Send your bet amount."
        ),
        "darts_intro": (
            "<b>Darts Rush</b>\n"
            "Choose your stake, then pick a style.\n\n"
            "Safe zone: <b>4-6</b> pays <b>x2</b>\n"
            "Bullseye: <b>6 only</b> pays <b>x5</b>\n\n"
            "Send your bet amount."
        ),
        "bet_saved": "Bet locked: <b>{amount}</b> Frisbucks. Choose your move.",
        "invalid_bet": "Enter a valid positive integer bet.",
        "bet_too_small": "Minimum bet is 1 Frisbuck.",
        "not_enough_balance": "Not enough balance for that bet.",
        "dice_result_win": (
            "<b>Dice settled</b>\n"
            "Roll: <b>{roll}</b>\n"
            "Call: <b>{prediction}</b>\n"
            "Net: <b>+{profit}</b> Frisbucks\n"
            "Balance: <b>{balance}</b>"
        ),
        "dice_result_loss": (
            "<b>Dice settled</b>\n"
            "Roll: <b>{roll}</b>\n"
            "Call: <b>{prediction}</b>\n"
            "Net: <b>-{bet}</b> Frisbucks\n"
            "Balance: <b>{balance}</b>"
        ),
        "darts_result_win": (
            "<b>Darts settled</b>\n"
            "Throw: <b>{roll}</b>\n"
            "Mode: <b>{mode}</b>\n"
            "Net: <b>+{profit}</b> Frisbucks\n"
            "Balance: <b>{balance}</b>"
        ),
        "darts_result_loss": (
            "<b>Darts settled</b>\n"
            "Throw: <b>{roll}</b>\n"
            "Mode: <b>{mode}</b>\n"
            "Net: <b>-{bet}</b> Frisbucks\n"
            "Balance: <b>{balance}</b>"
        ),
        "prediction_higher": "Higher",
        "prediction_lower": "Lower",
        "prediction_safe": "Safe zone",
        "prediction_bullseye": "Bullseye",
        "daily_claimed": (
            "<b>Daily drop claimed</b>\n"
            "Reward: <b>+{amount}</b> Frisbucks\n"
            "Balance: <b>{balance}</b>"
        ),
        "daily_wait": "Daily already claimed. Return in <b>{hours}h {minutes}m</b>.",
        "leaderboard": "<b>Top stacks</b>\n\n{rows}",
        "leaderboard_row": "{place}. {name} - {balance} Frisbucks",
        "history": "<b>Recent ledger</b>\n\n{rows}",
        "history_row": "{created_at} | {kind} | {amount} | balance {balance_after}",
        "history_empty": "No transactions yet.",
        "support_intro": (
            "<b>Support line</b>\n"
            "Send one text message and it will be forwarded to the admin."
        ),
        "support_sent": "Your message was delivered to support.",
        "language_choose": "Choose your language.",
        "language_changed": "Language updated.",
        "banned_notice": (
            "<b>Game access locked</b>\n"
            "Your account is banned from games, but support is still available."
        ),
        "cooldown": "Too fast. Wait <b>{seconds}</b> sec.",
        "unknown_command": "Use the menu buttons.",
        "cancelled": "Action cancelled.",
        "admin_only": "Admin only.",
        "admin_done": "Done.",
        "admin_usage_add": "Usage: /add_balance <telegram_id> <amount> [reason]",
        "admin_usage_take": "Usage: /take_balance <telegram_id> <amount> [reason]",
        "admin_usage_ban": "Usage: /ban <telegram_id>",
        "admin_usage_unban": "Usage: /unban <telegram_id>",
        "admin_usage_userinfo": "Usage: /userinfo <telegram_id>",
        "admin_usage_history": "Usage: /userhistory <telegram_id> [limit]",
        "admin_userinfo": (
            "<b>User card</b>\n"
            "ID: <code>{telegram_id}</code>\n"
            "Name: {full_name}\n"
            "Balance: {balance}\n"
            "Banned: {is_banned}\n"
            "Language: {language}\n"
            "Games: {games_played}\n"
            "W/L: {wins}/{losses}"
        ),
        "kind_welcome_bonus": "Welcome bonus",
        "kind_daily_bonus": "Daily bonus",
        "kind_admin_credit": "Admin credit",
        "kind_admin_debit": "Admin debit",
        "kind_dice_win": "Dice win",
        "kind_dice_loss": "Dice loss",
        "kind_darts_win": "Darts win",
        "kind_darts_loss": "Darts loss",
    },
    "ru": {
        "menu_profile": "Профиль",
        "menu_games": "Игры",
        "menu_daily": "Бонус",
        "menu_leaderboard": "Топ",
        "menu_support": "Поддержка",
        "menu_language": "Язык",
        "menu_history": "История",
        "menu_accept_rules": "Войти в казино",
        "menu_back": "Назад",
        "menu_cancel": "Отмена",
        "menu_open_games": "Открыть игры",
        "menu_open_profile": "Назад в лобби",
        "menu_open_history": "Открыть историю",
        "menu_open_support": "Написать в поддержку",
        "menu_open_daily": "Забрать бонус",
        "menu_open_leaderboard": "Открыть топ",
        "menu_open_language": "Сменить язык",
        "menu_play_again": "Сыграть еще",
        "menu_change_bet": "Сменить ставку",
        "menu_english": "English",
        "menu_russian": "Русский",
        "menu_dice_high": "Больше 4-6",
        "menu_dice_low": "Меньше 1-3",
        "menu_dart_safe": "Зона x2",
        "menu_dart_bull": "Буллзай x5",
        "game_dice_title": "Кости Больше / Меньше",
        "game_darts_title": "Darts Rush",
        "brand_title": "Frisbucks Casino",
        "brand_tagline": "Премиальный аркадный зал прямо в Telegram",
        "welcome_rules": (
            "<b>Frisbucks Casino</b>\n"
            "<blockquote>Это бесплатное социальное казино. Никаких реальных депозитов, выводов и оплат.</blockquote>\n"
            "Прими правила, получи стартовый стек <b>{amount} Frisbucks</b> и открой доступ в зал."
        ),
        "welcome_ready": (
            "<b>Доступ открыт</b>\n"
            "Добро пожаловать в зал. Твой стартовый стек: <b>{amount} Frisbucks</b>."
        ),
        "profile_card": (
            "<b>{title}</b>\n"
            "{tagline}\n\n"
            "<b>{display_name}</b>\n"
            "ID: <code>{telegram_id}</code>\n"
            "Баланс: <b>{balance}</b> Frisbucks\n"
            "Статус: <b>{status}</b>\n\n"
            "Сыграно: <b>{games_played}</b>\n"
            "W/L: <b>{wins}</b>/<b>{losses}</b>\n"
            "Поставлено: <b>{total_wagered}</b>\n"
            "Выиграно: <b>{total_won}</b>"
        ),
        "status_active": "Активен",
        "status_banned": "Игры заблокированы",
        "games_hub": (
            "<b>Игровой зал</b>\n"
            "Выбери стол:\n\n"
            "1. <b>Кости Больше / Меньше</b>\n"
            "Классический прогноз 50/50 с чистой выплатой <b>x2</b>.\n\n"
            "2. <b>Darts Rush</b>\n"
            "Бросок в мишень: <b>безопасная зона x2</b> или рискованный <b>буллзай x5</b>."
        ),
        "dice_intro": (
            "<b>Кости Больше / Меньше</b>\n"
            "Сначала ставка, потом прогноз.\n\n"
            "Больше побеждает на <b>4, 5, 6</b>\n"
            "Меньше побеждает на <b>1, 2, 3</b>\n"
            "Выплата: <b>x2</b>\n\n"
            "Отправь сумму ставки."
        ),
        "darts_intro": (
            "<b>Darts Rush</b>\n"
            "Выбери ставку, потом режим.\n\n"
            "Безопасная зона: <b>4-6</b> платит <b>x2</b>\n"
            "Буллзай: <b>только 6</b> платит <b>x5</b>\n\n"
            "Отправь сумму ставки."
        ),
        "bet_saved": "Ставка зафиксирована: <b>{amount}</b> Frisbucks. Выбери ход.",
        "invalid_bet": "Введи корректную положительную ставку числом.",
        "bet_too_small": "Минимальная ставка 1 Frisbuck.",
        "not_enough_balance": "Недостаточно баланса для такой ставки.",
        "dice_result_win": (
            "<b>Раунд костей завершен</b>\n"
            "Выпало: <b>{roll}</b>\n"
            "Прогноз: <b>{prediction}</b>\n"
            "Чистый плюс: <b>+{profit}</b> Frisbucks\n"
            "Баланс: <b>{balance}</b>"
        ),
        "dice_result_loss": (
            "<b>Раунд костей завершен</b>\n"
            "Выпало: <b>{roll}</b>\n"
            "Прогноз: <b>{prediction}</b>\n"
            "Чистый минус: <b>-{bet}</b> Frisbucks\n"
            "Баланс: <b>{balance}</b>"
        ),
        "darts_result_win": (
            "<b>Раунд дротиков завершен</b>\n"
            "Бросок: <b>{roll}</b>\n"
            "Режим: <b>{mode}</b>\n"
            "Чистый плюс: <b>+{profit}</b> Frisbucks\n"
            "Баланс: <b>{balance}</b>"
        ),
        "darts_result_loss": (
            "<b>Раунд дротиков завершен</b>\n"
            "Бросок: <b>{roll}</b>\n"
            "Режим: <b>{mode}</b>\n"
            "Чистый минус: <b>-{bet}</b> Frisbucks\n"
            "Баланс: <b>{balance}</b>"
        ),
        "prediction_higher": "Больше",
        "prediction_lower": "Меньше",
        "prediction_safe": "Безопасная зона",
        "prediction_bullseye": "Буллзай",
        "daily_claimed": (
            "<b>Ежедневный дроп получен</b>\n"
            "Награда: <b>+{amount}</b> Frisbucks\n"
            "Баланс: <b>{balance}</b>"
        ),
        "daily_wait": "Ежедневный бонус уже забран. Возвращайся через <b>{hours}ч {minutes}м</b>.",
        "leaderboard": "<b>Топ стеков</b>\n\n{rows}",
        "leaderboard_row": "{place}. {name} - {balance} Frisbucks",
        "history": "<b>Последние операции</b>\n\n{rows}",
        "history_row": "{created_at} | {kind} | {amount} | баланс {balance_after}",
        "history_empty": "История пока пустая.",
        "support_intro": (
            "<b>Линия поддержки</b>\n"
            "Отправь одно текстовое сообщение, и оно будет переслано администратору."
        ),
        "support_sent": "Сообщение доставлено в поддержку.",
        "language_choose": "Выбери язык.",
        "language_changed": "Язык обновлен.",
        "banned_notice": (
            "<b>Доступ к играм заблокирован</b>\n"
            "Твой аккаунт забанен в играх, но поддержка остается доступной."
        ),
        "cooldown": "Слишком быстро. Подожди <b>{seconds}</b> сек.",
        "unknown_command": "Используй кнопки меню.",
        "cancelled": "Действие отменено.",
        "admin_only": "Только для администратора.",
        "admin_done": "Готово.",
        "admin_usage_add": "Использование: /add_balance <telegram_id> <amount> [reason]",
        "admin_usage_take": "Использование: /take_balance <telegram_id> <amount> [reason]",
        "admin_usage_ban": "Использование: /ban <telegram_id>",
        "admin_usage_unban": "Использование: /unban <telegram_id>",
        "admin_usage_userinfo": "Использование: /userinfo <telegram_id>",
        "admin_usage_history": "Использование: /userhistory <telegram_id> [limit]",
        "admin_userinfo": (
            "<b>Карточка пользователя</b>\n"
            "ID: <code>{telegram_id}</code>\n"
            "Имя: {full_name}\n"
            "Баланс: {balance}\n"
            "Бан: {is_banned}\n"
            "Язык: {language}\n"
            "Игр: {games_played}\n"
            "W/L: {wins}/{losses}"
        ),
        "kind_welcome_bonus": "Стартовый бонус",
        "kind_daily_bonus": "Ежедневный бонус",
        "kind_admin_credit": "Админ пополнение",
        "kind_admin_debit": "Админ списание",
        "kind_dice_win": "Победа в костях",
        "kind_dice_loss": "Поражение в костях",
        "kind_darts_win": "Победа в дротиках",
        "kind_darts_loss": "Поражение в дротиках",
    },
}


def resolve_language(preferred: str | None, telegram_language: str | None, default: str) -> str:
    if preferred in TEXTS:
        return preferred
    if telegram_language:
        short = telegram_language.split("-")[0].lower()
        if short in TEXTS:
            return short
    return default if default in TEXTS else "en"


def t(language: str, key: str, **kwargs) -> str:
    base = TEXTS.get(language, TEXTS["en"])
    template = base.get(key, TEXTS["en"].get(key, key))
    return template.format(**kwargs)
