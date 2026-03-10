from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.services import is_admin, sync_user
from app.texts import t

router = Router()


def user_language(user) -> str:
    return user["language"] or "en"


async def reject_non_admin(message: Message, **data):
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    if is_admin(config, message.from_user.id):
        return user
    await message.answer(t(user_language(user), "admin_only"))
    return None


@router.message(Command("add_balance"))
async def add_balance(message: Message, **data) -> None:
    user = await reject_non_admin(message, **data)
    if not user:
        return
    db = data["db"]
    parts = (message.text or "").split(maxsplit=3)
    if len(parts) < 3:
        await message.answer(t(user_language(user), "admin_usage_add"))
        return
    try:
        telegram_id = int(parts[1])
        amount = int(parts[2])
    except ValueError:
        await message.answer(t(user_language(user), "admin_usage_add"))
        return
    reason = parts[3] if len(parts) > 3 else "bot_add_balance"
    db.ensure_user(telegram_id)
    db.change_balance(telegram_id, amount, "admin_credit", reason, message.from_user.id)
    await message.answer(t(user_language(user), "admin_done"))


@router.message(Command("take_balance"))
async def take_balance(message: Message, **data) -> None:
    user = await reject_non_admin(message, **data)
    if not user:
        return
    db = data["db"]
    parts = (message.text or "").split(maxsplit=3)
    if len(parts) < 3:
        await message.answer(t(user_language(user), "admin_usage_take"))
        return
    try:
        telegram_id = int(parts[1])
        amount = int(parts[2])
    except ValueError:
        await message.answer(t(user_language(user), "admin_usage_take"))
        return
    reason = parts[3] if len(parts) > 3 else "bot_take_balance"
    db.ensure_user(telegram_id)
    db.change_balance(telegram_id, -amount, "admin_debit", reason, message.from_user.id)
    await message.answer(t(user_language(user), "admin_done"))


@router.message(Command("ban"))
async def ban(message: Message, **data) -> None:
    user = await reject_non_admin(message, **data)
    if not user:
        return
    db = data["db"]
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        await message.answer(t(user_language(user), "admin_usage_ban"))
        return
    try:
        telegram_id = int(parts[1])
    except ValueError:
        await message.answer(t(user_language(user), "admin_usage_ban"))
        return
    db.ensure_user(telegram_id)
    db.set_ban(telegram_id, True)
    await message.answer(t(user_language(user), "admin_done"))


@router.message(Command("unban"))
async def unban(message: Message, **data) -> None:
    user = await reject_non_admin(message, **data)
    if not user:
        return
    db = data["db"]
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        await message.answer(t(user_language(user), "admin_usage_unban"))
        return
    try:
        telegram_id = int(parts[1])
    except ValueError:
        await message.answer(t(user_language(user), "admin_usage_unban"))
        return
    db.ensure_user(telegram_id)
    db.set_ban(telegram_id, False)
    await message.answer(t(user_language(user), "admin_done"))


@router.message(Command("userinfo"))
async def userinfo(message: Message, **data) -> None:
    user = await reject_non_admin(message, **data)
    if not user:
        return
    db = data["db"]
    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2:
        await message.answer(t(user_language(user), "admin_usage_userinfo"))
        return
    try:
        telegram_id = int(parts[1])
    except ValueError:
        await message.answer(t(user_language(user), "admin_usage_userinfo"))
        return
    target = db.get_user(telegram_id)
    if not target:
        await message.answer("User not found.")
        return
    await message.answer(
        t(
            user_language(user),
            "admin_userinfo",
            telegram_id=target["telegram_id"],
            full_name=target["full_name"],
            balance=target["balance"],
            is_banned=bool(target["is_banned"]),
            language=target["language"] or "-",
            games_played=target["games_played"],
            wins=target["wins"],
            losses=target["losses"],
        )
    )


@router.message(Command("userhistory"))
async def userhistory(message: Message, **data) -> None:
    user = await reject_non_admin(message, **data)
    if not user:
        return
    db = data["db"]
    parts = (message.text or "").split()
    if len(parts) < 2:
        await message.answer(t(user_language(user), "admin_usage_history"))
        return
    try:
        telegram_id = int(parts[1])
        limit = int(parts[2]) if len(parts) > 2 else 10
    except ValueError:
        await message.answer(t(user_language(user), "admin_usage_history"))
        return
    rows = db.get_transactions(telegram_id, limit=limit)
    if not rows:
        await message.answer(t(user_language(user), "history_empty"))
        return
    text = "\n".join(
        t(
            user_language(user),
            "history_row",
            created_at=row["created_at"].replace("T", " "),
            kind=row["kind"],
            amount=row["amount"],
            balance_after=row["balance_after"],
        )
        for row in rows
    )
    await message.answer(t(user_language(user), "history", rows=text))
