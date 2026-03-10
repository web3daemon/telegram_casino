from aiogram import html

from app.services import display_name
from app.texts import t


def format_profile_card(user) -> str:
    language = user["language"] or "en"
    status = t(language, "status_banned" if user["is_banned"] else "status_active")
    return t(
        language,
        "profile_card",
        title=t(language, "brand_title"),
        tagline=t(language, "brand_tagline"),
        display_name=html.quote(display_name(user)),
        telegram_id=user["telegram_id"],
        balance=user["balance"],
        status=status,
        games_played=user["games_played"],
        wins=user["wins"],
        losses=user["losses"],
        total_wagered=user["total_wagered"],
        total_won=user["total_won"],
    )


def format_history_kind(language: str, kind: str) -> str:
    return t(language, f"kind_{kind}")
