from datetime import UTC, datetime, timedelta

from aiogram.types import User

from app.database import Database
from app.texts import resolve_language


def sync_user(db: Database, tg_user: User, default_language: str):
    full_name = " ".join(part for part in [tg_user.first_name, tg_user.last_name] if part).strip()
    telegram_language = getattr(tg_user, "language_code", None)
    current = db.get_user(tg_user.id)
    preferred = current["language"] if current else None
    language = resolve_language(preferred, telegram_language, default_language)
    return db.ensure_user(
        telegram_id=tg_user.id,
        username=tg_user.username,
        full_name=full_name or tg_user.first_name or str(tg_user.id),
        language=language,
    )


def is_admin(config, telegram_id: int) -> bool:
    return telegram_id in config.admin_ids


def ensure_cooldown(db: Database, user, cooldown_seconds: int) -> int:
    if not user["last_action_at"]:
        return 0
    last_action = datetime.fromisoformat(user["last_action_at"])
    now = datetime.now(UTC)
    delta = now - last_action
    if delta >= timedelta(seconds=cooldown_seconds):
        return 0
    remaining = timedelta(seconds=cooldown_seconds) - delta
    return max(1, int(remaining.total_seconds()) + 1)


def touch_cooldown(db: Database, telegram_id: int) -> None:
    db.update_last_action(telegram_id, datetime.now(UTC).replace(microsecond=0).isoformat())


def daily_remaining(user) -> tuple[int, int] | None:
    if not user["last_daily_at"]:
        return None
    last_daily = datetime.fromisoformat(user["last_daily_at"])
    next_claim = last_daily + timedelta(hours=24)
    now = datetime.now(UTC)
    if now >= next_claim:
        return None
    remaining = next_claim - now
    hours = int(remaining.total_seconds() // 3600)
    minutes = int((remaining.total_seconds() % 3600) // 60)
    return hours, minutes


def display_name(user) -> str:
    return user["full_name"] or user["username"] or str(user["telegram_id"])


def localized_menu_aliases() -> dict[str, set[str]]:
    return {
        "profile": {"Profile", "Профиль"},
        "games": {"Games", "Игры"},
        "daily": {"Daily", "Бонус"},
        "leaderboard": {"Top", "Топ"},
        "history": {"History", "История"},
        "support": {"Support", "Поддержка"},
        "language": {"Language", "Язык"},
    }
