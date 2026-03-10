from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from aiogram.utils.chat_action import ChatActionSender

from app.callbacks import GameCallback
from app.keyboards import darts_keyboard, dice_keyboard, home_keyboard, result_keyboard, rules_keyboard
from app.services import ensure_cooldown, sync_user, touch_cooldown
from app.states import GameState
from app.texts import t

router = Router()


def user_language(user) -> str:
    return user["language"] or "en"


def ensure_play_allowed(user, language: str, welcome_bonus: int):
    if user["is_banned"]:
        return t(language, "banned_notice")
    if not user["accepted_rules"]:
        return t(language, "welcome_rules", amount=welcome_bonus)
    return None


def intro_text(language: str, game: str) -> str:
    return t(language, "dice_intro" if game == "dice" else "darts_intro")


def control_keyboard(language: str, game: str):
    return dice_keyboard(language) if game == "dice" else darts_keyboard(language)


@router.callback_query(GameCallback.filter(F.action == "open"))
async def open_game(callback: CallbackQuery, callback_data: GameCallback, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, callback.from_user, config.default_language)
    language = user_language(user)
    blocked = ensure_play_allowed(user, language, config.welcome_bonus)
    if blocked:
        markup = rules_keyboard(language) if not user["accepted_rules"] else home_keyboard(language)
        await callback.message.edit_text(blocked, reply_markup=markup)
        await callback.answer()
        return

    await state.set_state(GameState.waiting_bet)
    await state.update_data(game=callback_data.name)
    await callback.message.edit_text(
        intro_text(language, callback_data.name),
        reply_markup=control_keyboard(language, callback_data.name),
    )
    await callback.answer()


@router.message(GameState.waiting_bet, F.text)
async def capture_bet(message: Message, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, message.from_user, config.default_language)
    language = user_language(user)
    blocked = ensure_play_allowed(user, language, config.welcome_bonus)
    if blocked:
        await state.clear()
        markup = rules_keyboard(language) if not user["accepted_rules"] else home_keyboard(language)
        await message.answer(blocked, reply_markup=markup)
        return

    state_data = await state.get_data()
    game = state_data.get("game", "dice")

    try:
        bet = int((message.text or "").strip())
    except ValueError:
        await message.answer(t(language, "invalid_bet"))
        return

    if bet < 1:
        await message.answer(t(language, "bet_too_small"))
        return

    if user["balance"] < bet:
        await message.answer(t(language, "not_enough_balance"))
        return

    await state.update_data(bet=bet, game=game)
    await message.answer(
        t(language, "bet_saved", amount=bet),
        reply_markup=control_keyboard(language, game),
    )


@router.callback_query(GameCallback.filter((F.name == "dice") & (F.action.in_({"high", "low"}))))
async def play_dice(callback: CallbackQuery, callback_data: GameCallback, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, callback.from_user, config.default_language)
    language = user_language(user)
    blocked = ensure_play_allowed(user, language, config.welcome_bonus)
    if blocked:
        await state.clear()
        markup = rules_keyboard(language) if not user["accepted_rules"] else home_keyboard(language)
        await callback.message.edit_text(blocked, reply_markup=markup)
        await callback.answer()
        return

    cooldown = ensure_cooldown(db, user, config.game_cooldown_seconds)
    if cooldown:
        await callback.answer(t(language, "cooldown", seconds=cooldown), show_alert=True)
        return

    state_data = await state.get_data()
    bet = state_data.get("bet")
    if not bet:
        await state.set_state(GameState.waiting_bet)
        await state.update_data(game="dice")
        await callback.message.edit_text(t(language, "dice_intro"), reply_markup=dice_keyboard(language))
        await callback.answer()
        return

    prediction = callback_data.action
    touch_cooldown(db, callback.from_user.id)
    async with ChatActionSender.typing(bot=callback.bot, chat_id=callback.message.chat.id):
        dice_message = await callback.message.answer_dice()
    roll = dice_message.dice.value
    won = (prediction == "high" and roll >= 4) or (prediction == "low" and roll <= 3)
    payout = bet * 2 if won else 0
    balance = db.settle_game(
        telegram_id=callback.from_user.id,
        game="dice",
        bet=bet,
        payout=payout,
        result=f"roll={roll};prediction={prediction};bet={bet}",
    )
    await state.clear()
    if won:
        text = t(
            language,
            "dice_result_win",
            roll=roll,
            prediction=t(language, "prediction_higher" if prediction == "high" else "prediction_lower"),
            profit=payout - bet,
            balance=balance,
        )
    else:
        text = t(
            language,
            "dice_result_loss",
            roll=roll,
            prediction=t(language, "prediction_higher" if prediction == "high" else "prediction_lower"),
            bet=bet,
            balance=balance,
        )
    await callback.message.answer(text, reply_markup=result_keyboard(language, "dice"))
    await callback.answer()


@router.callback_query(GameCallback.filter((F.name == "darts") & (F.action.in_({"safe", "bull"}))))
async def play_darts(callback: CallbackQuery, callback_data: GameCallback, state: FSMContext, **data) -> None:
    config = data["config"]
    db = data["db"]
    user = sync_user(db, callback.from_user, config.default_language)
    language = user_language(user)
    blocked = ensure_play_allowed(user, language, config.welcome_bonus)
    if blocked:
        await state.clear()
        markup = rules_keyboard(language) if not user["accepted_rules"] else home_keyboard(language)
        await callback.message.edit_text(blocked, reply_markup=markup)
        await callback.answer()
        return

    cooldown = ensure_cooldown(db, user, config.game_cooldown_seconds)
    if cooldown:
        await callback.answer(t(language, "cooldown", seconds=cooldown), show_alert=True)
        return

    state_data = await state.get_data()
    bet = state_data.get("bet")
    if not bet:
        await state.set_state(GameState.waiting_bet)
        await state.update_data(game="darts")
        await callback.message.edit_text(t(language, "darts_intro"), reply_markup=darts_keyboard(language))
        await callback.answer()
        return

    mode = callback_data.action
    touch_cooldown(db, callback.from_user.id)
    async with ChatActionSender.typing(bot=callback.bot, chat_id=callback.message.chat.id):
        dart_message = await callback.message.answer_dice(emoji="\U0001F3AF")
    roll = dart_message.dice.value
    payout = 0
    if mode == "safe" and roll >= 4:
        payout = bet * 2
    if mode == "bull" and roll == 6:
        payout = bet * 5
    balance = db.settle_game(
        telegram_id=callback.from_user.id,
        game="darts",
        bet=bet,
        payout=payout,
        result=f"roll={roll};mode={mode};bet={bet}",
    )
    await state.clear()
    if payout:
        text = t(
            language,
            "darts_result_win",
            roll=roll,
            mode=t(language, "prediction_safe" if mode == "safe" else "prediction_bullseye"),
            profit=payout - bet,
            balance=balance,
        )
    else:
        text = t(
            language,
            "darts_result_loss",
            roll=roll,
            mode=t(language, "prediction_safe" if mode == "safe" else "prediction_bullseye"),
            bet=bet,
            balance=balance,
        )
    await callback.message.answer(text, reply_markup=result_keyboard(language, "darts"))
    await callback.answer()
