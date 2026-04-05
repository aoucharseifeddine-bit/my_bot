"""
⌨️  Keyboard Builder — All inline keyboards in one place
"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from content import CATEGORY_NAMES


def main_menu_keyboard() -> InlineKeyboardMarkup:
    """Main menu with all primary features."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="📚 ابدأ الدراسة",   callback_data="menu_study"),
            InlineKeyboardButton(text="🎓 تعلّم",          callback_data="menu_learn"),
        ],
        [
            InlineKeyboardButton(text="📊 إحصائياتي",      callback_data="menu_stats"),
            InlineKeyboardButton(text="🎁 مكافأة يومية",   callback_data="menu_daily"),
        ],
        [
            InlineKeyboardButton(text="👥 دعوة أصدقاء",    callback_data="menu_referral"),
        ],
    ])


def pomodoro_keyboard(running: bool = False) -> InlineKeyboardMarkup:
    """Pomodoro control buttons."""
    if running:
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="⛔ إيقاف الجلسة", callback_data="stop_pomodoro")],
            [InlineKeyboardButton(text="🏠 القائمة الرئيسية", callback_data="back_to_menu")],
        ])
    else:
        return InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="▶️ ابدأ الجلسة",  callback_data="start_pomodoro")],
            [InlineKeyboardButton(text="🏠 القائمة الرئيسية", callback_data="back_to_menu")],
        ])


def learn_categories_keyboard() -> InlineKeyboardMarkup:
    """Category selection keyboard."""
    buttons = [
        [InlineKeyboardButton(text=name, callback_data=f"category_{key}")]
        for key, name in CATEGORY_NAMES.items()
    ]
    buttons.append(
        [InlineKeyboardButton(text="🏠 القائمة الرئيسية", callback_data="back_to_menu")]
    )
    return InlineKeyboardMarkup(inline_keyboard=buttons)


def back_to_menu_keyboard() -> InlineKeyboardMarkup:
    """Simple back button."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🏠 القائمة الرئيسية", callback_data="back_to_menu")]
    ])
