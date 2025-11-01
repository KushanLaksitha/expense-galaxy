# database.py - Database connection and operations
import mysql.connector
from mysql.connector import Error
import hashlib
from datetime import datetime

class Database:
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='root',
                database='expense_galaxy'
            )
            if self.connection.is_connected():
                print("Successfully connected to MySQL database")
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
    
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()
    
    # User operations
    def register_user(self, username, email, password):
        try:
            cursor = self.connection.cursor()
            password_hash = self.hash_password(password)
            query = "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)"
            cursor.execute(query, (username, email, password_hash))
            self.connection.commit()
            return True, "Registration successful!"
        except Error as e:
            if 'Duplicate entry' in str(e):
                return False, "Username or email already exists"
            return False, f"Error: {str(e)}"
    
    def login_user(self, username, password):
        try:
            cursor = self.connection.cursor(dictionary=True)
            password_hash = self.hash_password(password)
            query = "SELECT * FROM users WHERE username = %s AND password_hash = %s"
            cursor.execute(query, (username, password_hash))
            user = cursor.fetchone()
            if user:
                return True, user
            return False, "Invalid username or password"
        except Error as e:
            return False, f"Error: {str(e)}"
    
    # Category operations
    def get_categories(self):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = "SELECT * FROM categories"
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching categories: {e}")
            return []
    
    # Income operations
    def add_income(self, user_id, amount, source, income_date, notes):
        try:
            cursor = self.connection.cursor()
            query = "INSERT INTO income (user_id, amount, source, income_date, notes) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (user_id, amount, source, income_date, notes))
            self.connection.commit()
            return True, "Income added successfully!"
        except Error as e:
            return False, f"Error: {str(e)}"
    
    def get_total_income(self, user_id, month_year=None):
        try:
            cursor = self.connection.cursor()
            if month_year:
                query = "SELECT SUM(amount) FROM income WHERE user_id = %s AND DATE_FORMAT(income_date, '%Y-%m') = %s"
                cursor.execute(query, (user_id, month_year))
            else:
                query = "SELECT SUM(amount) FROM income WHERE user_id = %s"
                cursor.execute(query, (user_id,))
            result = cursor.fetchone()[0]
            return float(result) if result else 0.0
        except Error as e:
            print(f"Error getting total income: {e}")
            return 0.0
    
    # Expense operations
    def add_expense(self, user_id, category_id, amount, expense_date, notes):
        try:
            cursor = self.connection.cursor()
            query = "INSERT INTO expenses (user_id, category_id, amount, expense_date, notes) VALUES (%s, %s, %s, %s, %s)"
            cursor.execute(query, (user_id, category_id, amount, expense_date, notes))
            self.connection.commit()
            return True, "Expense added successfully!"
        except Error as e:
            return False, f"Error: {str(e)}"
    
    def get_total_expenses(self, user_id, month_year=None):
        try:
            cursor = self.connection.cursor()
            if month_year:
                query = "SELECT SUM(amount) FROM expenses WHERE user_id = %s AND DATE_FORMAT(expense_date, '%Y-%m') = %s"
                cursor.execute(query, (user_id, month_year))
            else:
                query = "SELECT SUM(amount) FROM expenses WHERE user_id = %s"
                cursor.execute(query, (user_id,))
            result = cursor.fetchone()[0]
            return float(result) if result else 0.0
        except Error as e:
            print(f"Error getting total expenses: {e}")
            return 0.0
    
    def get_expenses_by_category(self, user_id, month_year=None):
        try:
            cursor = self.connection.cursor(dictionary=True)
            if month_year:
                query = """
                SELECT c.category_name, c.planet_color, c.icon_name, SUM(e.amount) as total
                FROM expenses e
                JOIN categories c ON e.category_id = c.category_id
                WHERE e.user_id = %s AND DATE_FORMAT(e.expense_date, '%Y-%m') = %s
                GROUP BY c.category_id, c.category_name, c.planet_color, c.icon_name
                """
                cursor.execute(query, (user_id, month_year))
            else:
                query = """
                SELECT c.category_name, c.planet_color, c.icon_name, SUM(e.amount) as total
                FROM expenses e
                JOIN categories c ON e.category_id = c.category_id
                WHERE e.user_id = %s
                GROUP BY c.category_id, c.category_name, c.planet_color, c.icon_name
                """
                cursor.execute(query, (user_id,))
            results = cursor.fetchall()
            # Convert Decimal to float
            for result in results:
                result['total'] = float(result['total'])
            return results
        except Error as e:
            print(f"Error getting expenses by category: {e}")
            return []
    
    def get_recent_expenses(self, user_id, limit=10):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
            SELECT e.*, c.category_name, c.planet_color
            FROM expenses e
            JOIN categories c ON e.category_id = c.category_id
            WHERE e.user_id = %s
            ORDER BY e.expense_date DESC, e.created_at DESC
            LIMIT %s
            """
            cursor.execute(query, (user_id, limit))
            results = cursor.fetchall()
            # Convert Decimal to float
            for result in results:
                result['amount'] = float(result['amount'])
            return results
        except Error as e:
            print(f"Error getting recent expenses: {e}")
            return []
    
    # Budget operations
    def set_budget(self, user_id, category_id, monthly_limit, month_year):
        try:
            cursor = self.connection.cursor()
            query = """
            INSERT INTO budgets (user_id, category_id, monthly_limit, month_year)
            VALUES (%s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE monthly_limit = %s
            """
            cursor.execute(query, (user_id, category_id, monthly_limit, month_year, monthly_limit))
            self.connection.commit()
            return True, "Budget set successfully!"
        except Error as e:
            return False, f"Error: {str(e)}"
    
    def get_budgets(self, user_id, month_year):
        try:
            cursor = self.connection.cursor(dictionary=True)
            query = """
            SELECT b.*, c.category_name
            FROM budgets b
            JOIN categories c ON b.category_id = c.category_id
            WHERE b.user_id = %s AND b.month_year = %s
            """
            cursor.execute(query, (user_id, month_year))
            return cursor.fetchall()
        except Error as e:
            print(f"Error getting budgets: {e}")
            return []
    
    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Database connection closed")