"""
🤖 Productivity & Learning Telegram Bot
Built with aiogram 3.x | Arabic UI | SQLite Database
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from database import init_db
from handlers import (
    start_handler,
    pomodoro_handler,
    learn_handler,
    stats_handler,
    referral_handler,
    daily_reward_handler,
)

# ── Logging ──────────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)
logger = logging.getLogger(__name__)


# ── Main entry point ─────────────────────────────────────────────────────────
async def main():
    # Initialize database
    await init_db()
    logger.info("✅ Database initialized")

    # Create bot & dispatcher
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher(storage=MemoryStorage())

    # Register all routers
    dp.include_router(start_handler.router)
    dp.include_router(pomodoro_handler.router)
    dp.include_router(learn_handler.router)
    dp.include_router(stats_handler.router)
    dp.include_router(referral_handler.router)
    dp.include_router(daily_reward_handler.router)

    logger.info("🚀 Bot is starting...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
