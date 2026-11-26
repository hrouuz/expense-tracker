
import sqlite3

conn = sqlite3.connect('expenses.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    purchase TEXT NOT NULL,
    amount REAL NOT NULL,
    date TEXT NOT NULL,
    category TEXT NOT NULL
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS budget (
    id INTEGER PRIMARY KEY,
    budget REAL NOT NULL
)
''')


cursor.execute('''
CREATE TABLE IF NOT EXISTS settings (
    id INTEGER PRIMARY KEY,
    currency TEXT NOT NULL DEFAULT 'CAD',
    theme TEXT NOT NULL DEFAULT 'dark'
)
''')


conn.commit()
conn.close()


def save_expense(purchase: str, amount: float,
                 expense_date: str, category: str):
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO expenses (purchase, amount, date, category)
        VALUES (?, ?, ?, ?)
    ''', (purchase, amount, expense_date, category))

    conn.commit()
    conn.close()


def get_all_expenses():
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    cursor.execute('''
        SELECT id, purchase, amount, date, category
        FROM expenses
        ORDER BY id DESC
    ''')

    expenses = cursor.fetchall()
    conn.close()
    return expenses


def delete_expense(expense_id: int):
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    cursor.execute('''
        DELETE FROM expenses
        WHERE id = ?
    ''', (expense_id,))

    conn.commit()
    conn.close()


def save_budget(budget: float):
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO budget (id, budget)
        VALUES (1, ?)
        ON CONFLICT(id)
        DO UPDATE SET budget = budget + excluded.budget
    ''', (budget,))

    conn.commit()
    conn.close()


def get_budget():
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    cursor.execute('''
        SELECT budget FROM budget WHERE id = 1
    ''')

    result = cursor.fetchone()
    conn.close()

    if result is not None:
        return result[0]
    else:
        return 0.0


def get_settings():
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    cursor.execute('''
        SELECT currency, theme
        FROM settings
        WHERE id = 1
    ''')

    result = cursor.fetchone()
    conn.close()

    if result is not None:
        return result

    return ('CAD', 'dark')


def save_settings(currency: str, theme: str):
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO settings (id, currency, theme)
        VALUES (1, ?, ?)
        ON CONFLICT(id)
        DO UPDATE SET
            currency = excluded.currency,
            theme = excluded.theme
    ''', (currency, theme))

    conn.commit()
    conn.close()
