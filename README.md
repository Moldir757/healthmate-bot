# HealthMate Bot

## Project Overview

HealthMate Bot is an interactive Telegram bot designed to help users maintain healthier daily habits in a simple and engaging way. The bot combines wellness tracking, health calculations, reminders, motivational support, and dynamic online content inside one convenient Telegram interface.

The main purpose of the project is to demonstrate practical Python programming skills through the development of a real-world application. During the project, concepts such as Object-Oriented Programming (OOP), asynchronous programming, file handling, API integration, and exception handling were implemented.

The bot was developed using the aiogram framework for Telegram bots and uses JSON files for persistent data storage.

## Main Features

- Water intake tracking
- Workout tracking
- Progress statistics with progress bar
- BMI calculator
- Calories calculator
- Reminder system
- Motivation quotes using external API
- Photo handling
- JSON data saving/loading
- Daily automatic progress reset
- Interactive keyboard buttons

### Water Intake Tracking

Users can track how much water they drink during the day. Each button click adds 250 ml to the daily total. The bot stores the progress in a JSON file, allowing the data to remain saved even after restarting the application.

### Workout Tracking

The bot allows users to log completed workouts. This feature demonstrates event-driven interaction and data updating in real time.

### Progress Statistics

The bot provides a visual progress system that displays:
- total water consumed,
- workout count,
- progress bar toward the daily water goal.

This feature makes the application more interactive and user-friendly.

### BMI Calculator

The bot calculates Body Mass Index (BMI) based on user weight and height. After calculation, the bot categorizes the result as:
- Underweight,
- Normal weight,
- Overweight,
- Obesity.

This demonstrates mathematical calculations, conditional statements, and user input processing.

### Calories Calculator

The calorie calculator estimates the user’s daily calorie needs based on:
- age,
- weight,
- height.

This feature demonstrates formulas, numerical calculations, and structured user interaction.

### Reminder System

The reminder system sends hydration reminders after a specific amount of time. This feature demonstrates asynchronous programming using asyncio.

### Motivation Quotes API

The bot connects to an external API to fetch real motivational quotes from the internet. This demonstrates:
- API integration,
- JSON response processing,
- dynamic content retrieval,
- internet-based functionality.

### Photo Handling

Users can send workout or fitness-related images to the bot. The bot responds with motivational feedback, demonstrating handling of different Telegram message types.

## Technical Concepts Used

### Object-Oriented Programming (OOP)

The project uses OOP principles to organize the code more effectively.

Classes used:
- Tracker
- WaterTracker

OOP concepts demonstrated:
- Classes and objects
- Constructors
- Inheritance

WaterTracker inherits from the base Tracker class to reuse common functionality.

### Data Persistence

The application uses a local JSON file:

```text
users.json
```

to store:
- water intake,
- workout count,
- current date.

This allows user data to persist after restarting the bot.

The bot also automatically resets daily progress statistics when a new day starts. This allows users to track water intake and workouts separately for each day.

### Exception Handling

The project uses try/except blocks to:
- prevent crashes,
- validate user input,
- handle API/network errors safely.

This improves the reliability and stability of the application.

### Asynchronous Programming

The bot uses asynchronous functions (async/await) to:
- handle multiple users,
- process reminders,
- manage Telegram events efficiently.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| aiogram | Telegram bot framework |
| JSON | Data storage |
| requests | API communication |
| asyncio | Asynchronous tasks |
| GitHub | Version control and project hosting |

## Project Structure

```text
healthmate_bot/
│
├── main.py
├── menu.py
├── tracker.py
├── users.json
├── screenshots/
└── README.md
```

### File Descriptions

#### main.py
Contains the main Telegram bot logic, handlers, calculations, API integration, and asynchronous reminder system.

#### menu.py
Contains interactive keyboard menu buttons.

#### tracker.py
Contains OOP classes used for tracking functionality.

#### users.json
Stores saved user data and daily statistics.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Moldir757/healthmate-bot.git
```

### 2. Install Required Libraries

```bash
pip install aiogram
pip install requests
```

### 3. Run the Bot

```bash
python main.py
```

## How to Use the Bot

### Start the Bot

```text
/start
```

After starting, the bot displays an interactive keyboard with all available features.

### Available Buttons

| Button | Function |
|---|---|
| Water | Adds water intake |
| Fitness | Logs workouts |
| Progress | Displays statistics |
| BMI | Calculates BMI |
| Calories | Estimates calories |
| Reminder | Activates reminder |
| Quote | Fetches motivational quote |

## Screenshots

### Main Menu
![Main Menu](screenshots/menu.jpg)

### Water Tracking
![Water](screenshots/water.jpg)
### Progress Statistics
![Progress](screenshots/progress.jpg)

### BMI Calculator
![BMI](screenshots/bmi.jpg)

### Calories Calculator
![Calories](screenshots/calories.jpg)

### Motivation Quote API
![Quote](screenshots/quote.jpg)

### Reminder System
![Reminder](screenshots/reminder.jpg)

### Photo Handling
![Photo](screenshots/photo.jpg)

## Challenges Faced During Development

Several technical challenges were encountered during development:
- organizing Telegram message handlers correctly,
- preventing duplicate responses,
- implementing asynchronous reminders,
- integrating external APIs,
- storing persistent user data,
- handling different message types,
- implementing automatic daily data reset.

These challenges helped improve understanding of Python application architecture and asynchronous programming.

## Team Contributions

| Team Member | Responsibilities |
|---|---|
| Omar Moldir | Bot logic, API integration, OOP implementation |
| Abdirasul Inzhu | Testing, documentation, UI improvements |

## Learning Outcomes

This project helped strengthen understanding of:
- Python programming,
- Telegram bot development,
- Object-Oriented Programming,
- asynchronous programming,
- API integration,
- file handling,
- exception handling,
- modular code organization.

## Conclusion

HealthMate Bot is a practical Telegram-based wellness assistant that combines health tracking, user interaction, online data retrieval, and persistent storage in one application.

The project demonstrates both theoretical and practical programming concepts while solving a real-world problem in an interactive and user-friendly way.