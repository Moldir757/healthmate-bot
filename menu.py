from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💧 Water")],
        [KeyboardButton(text="🏋 Fitness")],
        [KeyboardButton(text="📊 Progress")],
        [KeyboardButton(text="🧮 BMI")],
        [KeyboardButton(text="🔥 Calories")],
        [KeyboardButton(text="⏰ Reminder")],
        [KeyboardButton(text="💡 Quote")]
    ],
    resize_keyboard=True
)