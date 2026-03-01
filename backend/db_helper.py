import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger

logger = setup_logger("db_helper")

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="DB_HOST",
        user="DB_USER",
        password="DB_PASS",
        database="DB_DATABASE"
    )

    if connection.is_connected():
        print("Connection successful")
    else:
        print("Connection failed")

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    cursor.close()
    connection.close()


def fetch_expense_for_date(expense_date):
    logger.info(f"Fetching expense for date {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute(f"SELECT * FROM expenses WHERE expense_date = %s",(expense_date, ))
        expenses = cursor.fetchall()
        return expenses


def insert_expense(expense_date, amount, category, notes):
    logger.info(f"Inserting expense for date: {expense_date}, amount: {amount}, category: {category}, notes: {notes}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )

def delete_expense_for_date(expense_date):
    logger.info(f"Deleting expense for date {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(f"DELETE FROM expenses WHERE expense_date = %s", (expense_date, ))

def fetch_expense_summary(start_date, end_date):
    logger.info(f"Fetching expense summary: start date: {start_date}, end date: {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute('''SELECT category, SUM(amount) as total FROM expenses WHERE expense_date BETWEEN %s and %s GROUP BY category;''', (start_date, end_date))
        data = cursor.fetchall()
        return data

def fetch_expenses_summary_by_months(start_date, end_date):
    with get_db_cursor() as cursor:
        cursor.execute('''
            SELECT 
                DATE_FORMAT(expense_date, '%M %Y') as month,
                SUM(amount) as total
            FROM expenses
            WHERE expense_date BETWEEN %s AND %s
            GROUP BY DATE_FORMAT(expense_date, '%M %Y')
            ORDER BY MIN(expense_date)
        ''', (start_date, end_date))
        return cursor.fetchall()


if __name__ == "__main__":

    expenses = fetch_expense_for_date("2024-09-04")
    print(expenses)
    # delete_expense_for_date("2024-08-25")
    summary = fetch_expense_summary("2024-08-01", "2024-08-05")
    for expense in summary:
        print(expense)
    summary_month = fetch_expenses_summary_by_months("2024-08-01", "2024-10-31")
    print(summary_month)