from aiogram.fsm.state import State, StatesGroup


class GameState(StatesGroup):
    waiting_bet = State()


class SupportState(StatesGroup):
    waiting_message = State()
