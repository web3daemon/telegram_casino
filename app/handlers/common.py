from aiogram import F, Router
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from aiogram.utils.chat_action import ChatActionSender

from app.callbacks import LangCallback, NavCallback
from app.keyboards import (
    cancel_keyboard,
    games_keyboard,
    home_keyboard,
    language_keyboard,
    rules_keyboard,
)
from app.services import daily_remaining, display_name, localized_menu_aliases, sync_user
from app.states import SupportState
from app.texts import t
from app.ui import format_history_kind, format_profile_card

router = Router()
ALIASES = localized_menu_aliases()


def user_language(user) -> str:
    return user["language"] or "en"


async def send_profile(message: Message, user) -> None:
    language = user_language(user)
    async with ChatActionSender.typing(bot=message.bot, chat_id=message.chat.id):
        await message.answer(
            format_profile_card(user),
            reply_markup=home_keyboard(language),
        )


async def send_games_hub(message: Message, user) -> None:
    language = user_language(user)
    await message.answer(t(language, "games_hub"), reply_markup=games_keyboard(language))


async def send_history(message: Message, user, db) -> None:
    language = user_language(user)
    rows = db.get_transactions(message.from_user.id, limit=10)
    if not rows:
        await message.answer(t(language, "history_empty"), reply_markup=home_keyboard(language))
        return
    text_rows = "\n".join(
        t(
            language,
            "history_row",
            created_at=row["created_at"].replace("T", " "),
            kind=format_history_kind(language, row["kind"]),
            amount=row["amount"],
            balance_after=row["balance_after"],
        )
        for row in rows
    )
    await message.answer(t(language, "history", rows=text_rows), reply_markup=home_keyboard(language))


@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext, **data) -> None:
    await state.clear()
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    if not user["accepted_rules"]:
        await message.answer(
            t(language, "welcome_rules", amount=config.welcome_bonus),
            reply_markup=rules_keyboard(language),
        )
        return
    await send_profile(message, user)


@router.callback_query(F.data == "rules:accept")
async def accept_rules(callback: CallbackQuery, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, callback.from_user, config.default_language)
    language = user_language(user)
    db.accept_rules(callback.from_user.id, config.welcome_bonus)
    updated = db.get_user(callback.from_user.id)
    await callback.message.edit_text(t(language, "welcome_ready", amount=config.welcome_bonus))
    await callback.message.answer(
        format_profile_card(updated),
        reply_markup=home_keyboard(language),
    )
    await callback.answer()


@router.message(Command("profile"))
@router.message(F.text.in_(ALIASES["profile"]))
async def profile(message: Message, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    await send_profile(message, user)


@router.message(Command("games"))
@router.message(F.text.in_(ALIASES["games"]))
async def games(message: Message, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    await send_games_hub(message, user)


@router.message(Command("daily"))
@router.message(F.text.in_(ALIASES["daily"]))
async def daily_bonus(message: Message, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    if not user["accepted_rules"]:
        await message.answer(
            t(language, "welcome_rules", amount=config.welcome_bonus),
            reply_markup=rules_keyboard(language),
        )
        return
    remaining = daily_remaining(user)
    if remaining:
        await message.answer(
            t(language, "daily_wait", hours=remaining[0], minutes=remaining[1]),
            reply_markup=home_keyboard(language),
        )
        return

    balance = db.claim_daily(message.from_user.id, config.daily_bonus)
    await message.answer(
        t(language, "daily_claimed", amount=config.daily_bonus, balance=balance),
        reply_markup=home_keyboard(language),
    )


@router.message(Command("leaderboard"))
@router.message(F.text.in_(ALIASES["leaderboard"]))
async def leaderboard(message: Message, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    if not user["accepted_rules"]:
        await message.answer(
            t(language, "welcome_rules", amount=config.welcome_bonus),
            reply_markup=rules_keyboard(language),
        )
        return
    async with ChatActionSender.typing(bot=message.bot, chat_id=message.chat.id):
        top = db.get_top_users(limit=10)
    rows = "\n".join(
        t(
            language,
            "leaderboard_row",
            place=index,
            name=display_name(row),
            balance=row["balance"],
        )
        for index, row in enumerate(top, start=1)
    ) or "-"
    await message.answer(t(language, "leaderboard", rows=rows), reply_markup=home_keyboard(language))


@router.message(F.text.in_(ALIASES["history"]))
async def history(message: Message, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    if not user["accepted_rules"]:
        await message.answer(
            t(language, "welcome_rules", amount=config.welcome_bonus),
            reply_markup=rules_keyboard(language),
        )
        return
    await send_history(message, user, db)


@router.message(Command("support"))
@router.message(F.text.in_(ALIASES["support"]))
async def support(message: Message, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    await state.set_state(SupportState.waiting_message)
    await message.answer(t(language, "support_intro"), reply_markup=cancel_keyboard(language))


@router.message(SupportState.waiting_message, F.text)
async def support_message(message: Message, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    bot = message.bot
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    text = (
        "<b>Support message</b>\n"
        f"From: {display_name(user)}\n"
        f"ID: <code>{user['telegram_id']}</code>\n"
        f"Username: @{user['username'] or '-'}\n\n"
        f"{message.text}"
    )
    async with ChatActionSender.typing(bot=bot, chat_id=message.chat.id):
        for admin_id in config.admin_ids:
            await bot.send_message(admin_id, text)
    await state.clear()
    await message.answer(t(language, "support_sent"), reply_markup=home_keyboard(language))


@router.message(Command("language"))
@router.message(F.text.in_(ALIASES["language"]))
async def language(message: Message, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language_code = user_language(user)
    await message.answer(
        t(language_code, "language_choose"),
        reply_markup=language_keyboard(language_code),
    )


@router.callback_query(LangCallback.filter())
async def set_language(callback: CallbackQuery, callback_data: LangCallback, **data) -> None:
    config = data["config"]
    db = data["db"]
    sync_user(db, callback.from_user, config.default_language)
    db.set_language(callback.from_user.id, callback_data.code)
    updated = db.get_user(callback.from_user.id)
    await callback.message.edit_text(t(callback_data.code, "language_changed"))
    await callback.message.answer(
        format_profile_card(updated),
        reply_markup=home_keyboard(callback_data.code),
    )
    await callback.answer()


@router.callback_query(NavCallback.filter())
async def navigate(callback: CallbackQuery, callback_data: NavCallback, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, callback.from_user, config.default_language)
    language = user_language(user)
    await state.clear()

    if callback_data.target == "profile":
        await callback.message.edit_text(format_profile_card(user), reply_markup=home_keyboard(language))
    elif callback_data.target == "games":
        await callback.message.edit_text(t(language, "games_hub"), reply_markup=games_keyboard(language))
    elif callback_data.target == "daily":
        if not user["accepted_rules"]:
            await callback.message.edit_text(
                t(language, "welcome_rules", amount=config.welcome_bonus),
                reply_markup=rules_keyboard(language),
            )
            await callback.answer()
            return
        remaining = daily_remaining(user)
        if remaining:
            await callback.message.edit_text(
                t(language, "daily_wait", hours=remaining[0], minutes=remaining[1]),
                reply_markup=home_keyboard(language),
            )
        else:
            balance = db.claim_daily(callback.from_user.id, config.daily_bonus)
            await callback.message.edit_text(
                t(language, "daily_claimed", amount=config.daily_bonus, balance=balance),
                reply_markup=home_keyboard(language),
            )
    elif callback_data.target == "leaderboard":
        if not user["accepted_rules"]:
            await callback.message.edit_text(
                t(language, "welcome_rules", amount=config.welcome_bonus),
                reply_markup=rules_keyboard(language),
            )
            await callback.answer()
            return
        top = db.get_top_users(limit=10)
        rows = "\n".join(
            t(language, "leaderboard_row", place=index, name=display_name(row), balance=row["balance"])
            for index, row in enumerate(top, start=1)
        ) or "-"
        await callback.message.edit_text(t(language, "leaderboard", rows=rows), reply_markup=home_keyboard(language))
    elif callback_data.target == "history":
        if not user["accepted_rules"]:
            await callback.message.edit_text(
                t(language, "welcome_rules", amount=config.welcome_bonus),
                reply_markup=rules_keyboard(language),
            )
            await callback.answer()
            return
        rows = db.get_transactions(callback.from_user.id, limit=10)
        if not rows:
            await callback.message.edit_text(t(language, "history_empty"), reply_markup=home_keyboard(language))
        else:
            text_rows = "\n".join(
                t(
                    language,
                    "history_row",
                    created_at=row["created_at"].replace("T", " "),
                    kind=format_history_kind(language, row["kind"]),
                    amount=row["amount"],
                    balance_after=row["balance_after"],
                )
                for row in rows
            )
            await callback.message.edit_text(t(language, "history", rows=text_rows), reply_markup=home_keyboard(language))
    elif callback_data.target == "support":
        await state.set_state(SupportState.waiting_message)
        await callback.message.edit_text(t(language, "support_intro"), reply_markup=cancel_keyboard(language))
    elif callback_data.target == "language":
        await callback.message.edit_text(t(language, "language_choose"), reply_markup=language_keyboard(language))

    await callback.answer()


@router.callback_query(F.data == "action:cancel")
async def cancel_action(callback: CallbackQuery, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, callback.from_user, config.default_language)
    language = user_language(user)
    await state.clear()
    await callback.message.edit_text(t(language, "cancelled"), reply_markup=home_keyboard(language))
    await callback.answer()


@router.message(F.text.startswith("/"))
async def unknown_command(message: Message, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    await message.answer(t(language, "unknown_command"), reply_markup=home_keyboard(language))
