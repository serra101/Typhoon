# Typhoon

A desktop typing speed and accuracy trainer built with **Python**, **Pygame**, and **MySQL**.

Typhoon presents randomized 31-word typing prompts, tracks real-time **WPM** (Words Per Minute) and **accuracy**, saves new high scores to a MySQL leaderboard, and displays the top 10 players.

## Features

- **Real-time typing metrics**: Live WPM and accuracy updates while typing.
- **Visual character feedback**: Highlights the active character, typed characters, mistakes, and spaces.
- **High-score leaderboard**: Prompts for a username on a new high score and persists top scores in MySQL.
- **Quick restart**: Press `Tab` anytime (or click the reload icon) to generate a fresh word prompt, or press `Enter` on the results screen.
- **Credits screen**: View project team members from the main typing screen.

## Prerequisites

- **Python** 3.10 or higher
- **MySQL Server** (local MySQL, XAMPP, MariaDB, or a remote MySQL instance)

## Setup & Installation

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <repo-folder>
```

### 2. Create a virtual environment and install dependencies

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure database credentials (optional)

By default, Typhoon connects to MySQL using:
- Host: `localhost`
- Port: `3306`
- User: `root`
- Password: *(empty)*
- Database: `typhoon`

If your MySQL setup uses different credentials, copy `.env.example` to `.env` and update the values:

```bash
cp .env.example .env
```

On Windows PowerShell:
```powershell
Copy-Item .env.example .env
```

### 4. Initialize and seed the MySQL database

Make sure your MySQL server is running, then run the automated setup script:

```bash
python setup_db.py
```

This creates the `typhoon` database, sets up the `words` and `leaderboard` tables, and seeds the `words` table with typing practice words.

*(Alternative)* You can also import [`schema.sql`](schema.sql) directly via MySQL CLI, MySQL Workbench, or phpMyAdmin:

```bash
mysql -u root -p < schema.sql
```

> **Note:** `texts.py` selects 31 random words per session, so the `words` table must contain at least 31 words.

## Running the App

```bash
python main.py
```

## Controls

- **Type** the displayed words (letters and spaces) to measure WPM and accuracy.
- **`Tab`**: Restart immediately with a new random set of words.
- **`Enter`** (on results screen) or **Reload icon**: Start a new typing session.
- **Leaderboard icon** (top-right): View the top 10 saved high scores.
- **`Credits`** (bottom-center): View the project contributors.

## Project Structure

```text
├── main.py                  # Application entry point and splash screen
├── messages.py              # Typing screen UI, input handling, and results view
├── scores.py                # MySQL leaderboard queries, high-score prompt, and UI
├── texts.py                 # Random word-set fetcher from MySQL
├── credits.py               # Project contributors screen
├── db_config.py             # Environment / .env database configuration loader
├── setup_db.py              # One-command MySQL database & table initializer
├── schema.sql               # SQL schema and seed word list
├── requirements.txt         # Python package dependencies
├── .env.example             # Sample environment variables for MySQL
├── .gitignore               # Git ignore rules
└── *.ttf / *.png / *.jpeg   # Bundled fonts and UI graphics
```

