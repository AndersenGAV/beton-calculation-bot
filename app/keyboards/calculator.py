from aiogram.types import InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup
from aiogram.utils.keyboard import InlineKeyboardBuilder

from app.domain.models import ConcretePrice, SEASON_LABELS

NEW_CALCULATION_BUTTON_TEXT = "Новый расчет"


def build_main_menu_keyboard() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=NEW_CALCULATION_BUTTON_TEXT)],
        ],
        resize_keyboard=True,
    )


def build_concrete_keyboard(items: list[ConcretePrice]) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()

    for index, item in enumerate(items):
        builder.button(text=item.short_label, callback_data=f"concrete:{index}")

    if items:
        builder.adjust(1)

    return builder.as_markup()


def build_season_keyboard() -> InlineKeyboardMarkup:
    """Build inline keyboard for season selection with back button."""
    builder = InlineKeyboardBuilder()

    for season_key, label in SEASON_LABELS.items():
        builder.button(text=label, callback_data=f"season:{season_key}")

    builder.button(text="◀️ Назад", callback_data="back:concrete")
    builder.adjust(1)
    return builder.as_markup()


def build_back_keyboard(target: str) -> InlineKeyboardMarkup:
    builder = InlineKeyboardBuilder()
    builder.button(text="◀️ Назад", callback_data=f"back:{target}")
    return builder.as_markup()
