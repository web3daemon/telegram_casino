from aiogram.filters.callback_data import CallbackData


class NavCallback(CallbackData, prefix="nav"):
    target: str


class LangCallback(CallbackData, prefix="lang"):
    code: str


class GameCallback(CallbackData, prefix="game"):
    name: str
    action: str

