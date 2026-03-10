from aiogram.types import InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.callbacks import GameCallback, LangCallback, NavCallback
from app.texts import t


def main_menu(language: str) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=t(language, "menu_profile")),
                KeyboardButton(text=t(language, "menu_games")),
            ],
            [
                KeyboardButton(text=t(language, "menu_daily")),
                KeyboardButton(text=t(language, "menu_leaderboard")),
            ],
            [
                KeyboardButton(text=t(language, "menu_history")),
                KeyboardButton(text=t(language, "menu_support")),
            ],
            [KeyboardButton(text=t(language, "menu_language"))],
        ],
        resize_keyboard=True,
    )


def rules_keyboard(language: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "menu_accept_rules"), callback_data="rules:accept")
    return builder.as_markup()


def home_keyboard(language: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "menu_open_games"), callback_data=NavCallback(target="games").pack())
    builder.button(text=t(language, "menu_open_daily"), callback_data=NavCallback(target="daily").pack())
    builder.button(text=t(language, "menu_open_leaderboard"), callback_data=NavCallback(target="leaderboard").pack())
    builder.button(text=t(language, "menu_open_history"), callback_data=NavCallback(target="history").pack())
    builder.button(text=t(language, "menu_open_support"), callback_data=NavCallback(target="support").pack())
    builder.button(text=t(language, "menu_open_language"), callback_data=NavCallback(target="language").pack())
    builder.adjust(2, 2, 2)
    return builder.as_markup()


def games_keyboard(language: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "game_dice_title"), callback_data=GameCallback(name="dice", action="open").pack())
    builder.button(text=t(language, "game_darts_title"), callback_data=GameCallback(name="darts", action="open").pack())
    builder.button(text=t(language, "menu_open_profile"), callback_data=NavCallback(target="profile").pack())
    builder.adjust(1)
    return builder.as_markup()


def dice_keyboard(language: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "menu_dice_high"), callback_data=GameCallback(name="dice", action="high").pack())
    builder.button(text=t(language, "menu_dice_low"), callback_data=GameCallback(name="dice", action="low").pack())
    builder.button(text=t(language, "menu_change_bet"), callback_data=GameCallback(name="dice", action="open").pack())
    builder.button(text=t(language, "menu_open_profile"), callback_data=NavCallback(target="games").pack())
    builder.adjust(1)
    return builder.as_markup()


def darts_keyboard(language: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "menu_dart_safe"), callback_data=GameCallback(name="darts", action="safe").pack())
    builder.button(text=t(language, "menu_dart_bull"), callback_data=GameCallback(name="darts", action="bull").pack())
    builder.button(text=t(language, "menu_change_bet"), callback_data=GameCallback(name="darts", action="open").pack())
    builder.button(text=t(language, "menu_open_profile"), callback_data=NavCallback(target="games").pack())
    builder.adjust(1)
    return builder.as_markup()


def result_keyboard(language: str, game: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "menu_play_again"), callback_data=GameCallback(name=game, action="open").pack())
    builder.button(text=t(language, "menu_open_profile"), callback_data=NavCallback(target="games").pack())
    builder.adjust(1)
    return builder.as_markup()


def language_keyboard(language: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "menu_english"), callback_data=LangCallback(code="en").pack())
    builder.button(text=t(language, "menu_russian"), callback_data=LangCallback(code="ru").pack())
    builder.button(text=t(language, "menu_open_profile"), callback_data=NavCallback(target="profile").pack())
    builder.adjust(1)
    return builder.as_markup()


def cancel_keyboard(language: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text=t(language, "menu_cancel"), callback_data="action:cancel")
    return builder.as_markup()
