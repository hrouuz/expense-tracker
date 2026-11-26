import csv
import io
from flask import Response
from database import get_settings, save_settings
from flask import Flask, render_template, request, redirect, url_for
from main import calculate_expenses, read_expenses
from database import save_expense, save_budget, get_budget, delete_expense
from datetime import date
import math

app = Flask(__name__)

CATEGORIES = ['food', 'shopping', 'transport', 'entertainment', 'other']


def add_expense_from_form():
    try:
        amount = float(request.form.get('amount'))
        purchase = request.form.get('purchase', '').strip()
        category = request.form.get('category')

        if (amount > 0 and math.isfinite(amount)
                and purchase != ''
                and category in CATEGORIES):
            save_expense(purchase, amount, str(date.today()), category)
            return True

    except (ValueError, TypeError):
        pass

    return False

@app.context_processor
def inject_settings():
    currency, theme = get_settings()
    return {
        'currency': currency,
        'theme': theme
    }


@app.template_filter('money')
def format_money(amount):
    currency, theme = get_settings()

    symbols = {
        'CAD': 'CAD $',
        'USD': 'USD $',
        'EUR': '€',
        'TND': 'TND '
    }

    symbol = symbols.get(currency, 'CAD $')
    return f'{symbol}{amount:,.2f}'



@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        if add_expense_from_form():
            return redirect(url_for('home'))
        print('Invalid expense.')

    total_balance = get_budget()
    total_spent = calculate_expenses()
    remaining_budget = total_balance - total_spent

    return render_template(
        'index.html',
        initial_budget=total_balance,
        total_spent=total_spent,
        remaining_budget=remaining_budget,
        expenses=read_expenses()
    )


@app.route('/expenses', methods=['GET', 'POST'])
def expenses_page():
    if request.method == 'POST':
        if add_expense_from_form():
            return redirect(url_for('expenses_page'))
        print('Invalid expense.')

    all_expenses = read_expenses()

    selected_category = request.args.get('category', 'all')

    if selected_category not in CATEGORIES:
        selected_category = 'all'

    if selected_category == 'all':
        displayed_expenses = all_expenses
    else:
        displayed_expenses = [
            expense for expense in all_expenses
            if expense[4] == selected_category
        ]

    total_spent = calculate_expenses()

    return render_template(
        'expenses.html',
        expenses=displayed_expenses,
        total_spent=total_spent,
        expense_count=len(all_expenses),
        selected_category=selected_category
    )


@app.route('/budget', methods=['GET', 'POST'])
def budget():
    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'set_budget':
            try:
                amount = float(request.form.get('monthly_budget'))

                if amount > 0 and math.isfinite(amount):
                    save_budget(amount)
                    return redirect(url_for('budget'))

            except (ValueError, TypeError):
                pass

            print('Invalid amount.')

    total_balance = get_budget()
    total_spent = calculate_expenses()
    remaining_budget = total_balance - total_spent

    return render_template(
        'budget.html',
        monthly_budget=total_balance,
        spent_this_month=total_spent,
        remaining_this_month=remaining_budget,
        total_balance=total_balance
    )


@app.route('/delete_expense/<int:expense_id>', methods=['POST'])
def delete_expense_route(expense_id):
    delete_expense(expense_id)

    if request.form.get('next_page') == 'expenses':
        return redirect(url_for('expenses_page'))

    return redirect(url_for('home'))


@app.route('/settings', methods=['GET', 'POST'])
def settings_page():
    if request.method == 'POST':
        currency = request.form.get('currency')
        theme = request.form.get('theme')

        valid_currencies = ['CAD', 'USD', 'EUR', 'TND']
        valid_themes = ['dark', 'light']

        if (currency in valid_currencies
                and theme in valid_themes):
            save_settings(currency, theme)
            return redirect(url_for('settings_page'))

        return 'Invalid settings.', 400

    currency, theme = get_settings()

    return render_template(
        'settings.html',
        currency=currency,
        theme=theme
    )


@app.route('/export_expenses')
def export_expenses():
    expenses = read_expenses()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        'ID', 'Purchase', 'Amount', 'Date', 'Category'
    ])

    for expense in expenses:
        writer.writerow(expense)

    return Response(
        output.getvalue(),
        mimetype='text/csv; charset=utf-8',
        headers={
            'Content-Disposition':
                'attachment; filename=expenses_export.csv'
        }
    )



if __name__ == '__main__':
    app.run(debug=True)
