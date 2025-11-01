# screens/__init__.py
# This file makes the screens directory a Python package

from screens.login_screen import LoginScreen
from screens.register_screen import RegisterScreen
from screens.dashboard_screen import DashboardScreen
from screens.galaxy_screen import GalaxyScreen
from screens.add_transaction_screen import AddTransactionScreen
from screens.reports_screen import ReportsScreen

__all__ = [
    'LoginScreen',
    'RegisterScreen',
    'DashboardScreen',
    'GalaxyScreen',
    'AddTransactionScreen',
    'ReportsScreen'
]