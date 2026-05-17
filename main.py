from aiogram import Bot, Dispatcher
from aiogram.types import Message
from aiogram.filters import CommandStart, Command
from menu import main_menu
from tracker import WaterTracker

import asyncio
import json
import random
import requests

from datetime import date

TOKEN = "8992074083:AAF-M9RZZac43PUeVFO2I_V_Ecq9q3866FI"

bot = Bot(token=TOKEN)
dp = Dispatcher()


# TODAY DATE
today = str(date.today())


# LOAD DATA
try:
    with open("users.json", "r") as file:

        data = json.load(file)

        saved_date = data.get("date")

        if saved_date == today:

            water_amount = data.get("water", 0)
            workouts = data.get("workouts", 0)

        else:
            water_amount = 0
            workouts = 0

except:
    water_amount = 0
    workouts = 0


# OOP
tracker = WaterTracker(2000)


# MOTIVATION MESSAGES
motivation_messages = [
    "Amazing job! 💪",
    "Keep going! 🌟",
    "You're building healthy habits 💙",
    "Great work today 🔥",
    "Hydration is important 💧"
]


# SAVE FUNCTION
def save_data():

    data = {
        "date": str(date.today()),
        "water": water_amount,
        "workouts": workouts
    }

    with open("users.json", "w") as file:
        json.dump(data, file)


# START COMMAND
@dp.message(CommandStart())
async def start(message: Message):

    await message.answer(
        "Welcome to HealthMate Bot!",
        reply_markup=main_menu
    )


# BMI COMMAND
@dp.message(Command("bmi"))
async def bmi_calculator(message: Message):

    try:
        data = message.text.split()

        weight = float(data[1])
        height = float(data[2]) / 100

        bmi = weight / (height ** 2)

        if bmi < 18.5:
            result = "Underweight ⚠"

        elif bmi < 25:
            result = "Normal weight ✅"

        elif bmi < 30:
            result = "Overweight ⚠"

        else:
            result = "Obesity ❌"

        await message.answer(
            f"🧮 Your BMI: {bmi:.1f}\n\n{result}"
        )

    except:
        await message.answer(
            "Usage:\n/bmi weight height\n\nExample:\n/bmi 45 153"
        )


# CALORIES COMMAND
@dp.message(Command("calories"))
async def calories_calculator(message: Message):

    try:
        data = message.text.split()

        age = int(data[1])
        weight = float(data[2])
        height = float(data[3])

        calories = 10 * weight + 6.25 * height - 5 * age + 5

        await message.answer(
            f"🔥 Estimated daily calories:\n{calories:.0f} kcal"
        )

    except:
        await message.answer(
            "Usage:\n/calories age weight height\n\nExample:\n/calories 18 45 153"
        )


# PHOTO HANDLER
@dp.message(lambda message: message.photo)
async def photo_handler(message: Message):

    await message.answer(
        "Amazing workout! 💪📸\nKeep going!"
    )


# MAIN BOT HANDLER
@dp.message()
async def water_tracker(message: Message):

    global water_amount, workouts

    if not message.text:
        return

    if message.text.startswith("/"):
        return


    # WATER
    if message.text == "💧 Water":

        water_amount += 250

        tracker.add_water(250)

        save_data()

        random_message = random.choice(motivation_messages)

        await message.answer(
            f"You drank 250 ml 💧\n"
            f"Total today: {water_amount} ml\n\n"
            f"{random_message}"
        )


    # BMI BUTTON
    elif message.text == "🧮 BMI":

        await message.answer(
            "Send your data like this:\n\n45 153\n\n(weight height)"
        )


    # CALORIES BUTTON
    elif message.text == "🔥 Calories":

        await message.answer(
            "Send:\n\n18 45 153\n\n(age weight height)"
        )


    # REMINDER BUTTON
    elif message.text == "⏰ Reminder":

        await message.answer(
            "⏰ Reminder activated!\nYou will get a reminder in 30 minutes."
        )

        asyncio.create_task(send_reminder(message))


    # QUOTE API
    elif message.text == "💡 Quote":

        try:
            response = requests.get(
                "https://zenquotes.io/api/random"
            )

            data = response.json()

            quote = data[0]["q"]
            author = data[0]["a"]

            await message.answer(
                f"💡 Motivation Quote\n\n"
                f"{quote}\n\n"
                f"— {author}"
            )

        except:
            await message.answer(
                "⚠ Could not load quote."
            )


    # PROGRESS
    elif message.text == "📊 Progress":

        percent = int((water_amount / tracker.goal) * 10)

        if percent > 10:
            percent = 10

        progress_bar = "█" * percent + "░" * (10 - percent)

        await message.answer(
            f"📊 Your Progress\n\n"
            f"💧 Water Progress\n"
            f"{progress_bar}\n\n"
            f"{water_amount} / {tracker.goal} ml\n\n"
            f"🏋 Workouts completed: {workouts}"
        )


    # FITNESS
    elif message.text == "🏋 Fitness":

        workouts += 1

        save_data()

        await message.answer(
            f"🏋 Workout completed!\n"
            f"Total workouts: {workouts}"
        )


    # BMI TEXT INPUT
    elif len(message.text.split()) == 2:

        try:
            data = message.text.split()

            weight = float(data[0])
            height = float(data[1]) / 100

            bmi = weight / (height ** 2)

            if bmi < 18.5:
                result = "Underweight ⚠"

            elif bmi < 25:
                result = "Normal weight ✅"

            elif bmi < 30:
                result = "Overweight ⚠"

            else:
                result = "Obesity ❌"

            await message.answer(
                f"🧮 Your BMI: {bmi:.1f}\n\n{result}"
            )

        except:
            pass


    # CALORIES TEXT INPUT
    elif len(message.text.split()) == 3:

        try:
            data = message.text.split()

            age = int(data[0])
            weight = float(data[1])
            height = float(data[2])

            calories = 10 * weight + 6.25 * height - 5 * age + 5

            await message.answer(
                f"🔥 Estimated daily calories:\n"
                f"{calories:.0f} kcal"
            )

        except:
            pass


# REMINDER FUNCTION
async def send_reminder(message: Message):

    await asyncio.sleep(1800)

    await message.answer(
        "💧 Time to drink water!"
    )


# START BOT
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())