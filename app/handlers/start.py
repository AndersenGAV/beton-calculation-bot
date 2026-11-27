from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.keyboards.calculator import build_concrete_keyboard
from app.services.price_loader import load_concrete_prices

router = Router()

WELCOME_TEXT = (
    "Привет! Это бот для расчёта стоимости бетона.\n\n"
    "Выбери марку бетона:"
)

RESET_TEXT = "🔄 Начинаем заново.\n\nВыбери марку бетона:"

HELP_TEXT = (
    "Доступные команды:\n"
    "/start - новый расчёт (сброс)\n"
    "/help - помощь"
)

MSG_PRICE_LOAD_FAILED = "Не удалось загрузить прайс. Проверь файл prices/prices.xlsx."
MSG_EMPTY_CONCRETE = "Список марок пуст. Проверь Excel-файл с ценами."


@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext) -> None:
    """Handle /start — always clears state and shows concrete selection."""
    data = await state.get_data()
    had_previous = bool(data)

    await state.clear()

    try:
        items = load_concrete_prices()
    except Exception:
        await message.answer(MSG_PRICE_LOAD_FAILED)
        return

    if not items:
        await message.answer(MSG_EMPTY_CONCRETE)
        return

    text = RESET_TEXT if had_previous else WELCOME_TEXT

    await message.answer(
        text,
        reply_markup=build_concrete_keyboard(items),
    )


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(HELP_TEXT)
