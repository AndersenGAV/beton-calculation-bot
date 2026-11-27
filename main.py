import asyncio

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand

from app.config import load_settings
from app.handlers.calculator import router as calculator_router
from app.handlers.start import router as start_router


async def set_bot_commands(bot: Bot) -> None:
    """Register bot commands so users see them in Telegram's '/' menu."""
    commands = [
        BotCommand(command="start", description="Новый расчёт (сброс)"),
        BotCommand(command="help", description="Помощь"),
    ]
    await bot.set_my_commands(commands)


async def main() -> None:
    settings = load_settings()
    bot = Bot(token=settings.bot_token)
    dispatcher = Dispatcher()

    dispatcher.include_router(start_router)
    dispatcher.include_router(calculator_router)

    await bot.delete_webhook(drop_pending_updates=True)
    await set_bot_commands(bot)
    await dispatcher.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
