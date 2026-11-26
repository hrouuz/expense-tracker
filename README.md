# Expense Tracker

A personal expense tracker built with **Python, Flask, SQLite, HTML, and CSS**.

Use the web app to record purchases, add money to your budget, and see how much you have spent and how much remains.

## Features

- **Dashboard:** View total money added, total spending, remaining balance, and recorded expenses.
- **Expenses:** Add expenses, review expense history, filter by category, and delete expenses.
- **Budget:** Add money to your balance and see how much remains after expenses.
- **Settings:** Choose a display currency (CAD, USD, EUR, or TND) and switch between light and dark themes.
- **CSV export:** Download your expense history as a CSV file.
- **SQLite storage:** Store expenses, budget information, and settings locally.

> **Note:** Selecting a currency changes the displayed currency label only. The app does not convert amounts using exchange rates.

## Technologies

- Python
- Flask
- SQLite (included with Python)
- HTML and CSS

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/hrouuz/expense-tracker.git
cd expense-tracker
```

### 2. Create and activate a virtual environment

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the website

```bash
python -m flask --app app run --debug
```

Open **http://127.0.0.1:5000** in your browser.

The app creates its local SQLite database when the database module is first loaded. The `expenses.db` file is excluded from Git, so everyone starts with their own local data.

## Project structure

```text
expense-tracker/
├── app.py               # Flask routes and website functionality
├── main.py              # Expense calculations and terminal interface
├── database.py          # SQLite tables and database functions
├── requirements.txt     # Python dependencies
├── static/
│   └── style.css        # Website styling
├── templates/
│   ├── index.html       # Dashboard
│   ├── expenses.html    # Expense management
│   ├── budget.html      # Budget page
│   └── settings.html    # Preferences and CSV export
└── .gitignore           # Files excluded from Git
```

## How the balance works

```text
Total balance = All money added
Total spent = Sum of all recorded expenses
Remaining balance = Total balance - Total spent
```

The app uses a **cumulative balance**, not an automatically resetting monthly budget.

## Privacy

The SQLite database (`expenses.db`) and local expense exports are ignored by Git. Avoid committing personal financial data, credentials, or access tokens.

## Project status

An ongoing learning project. Future improvements may include better reporting, data visualization, and additional usability features.
