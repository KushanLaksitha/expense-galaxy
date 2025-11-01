# main.py - Expense Galaxy Main Application
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.lang import Builder
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from kivy.core.window import Window
from database import Database
from screens.login_screen import LoginScreen
from screens.register_screen import RegisterScreen
from screens.dashboard_screen import DashboardScreen
from screens.galaxy_screen import GalaxyScreen
from screens.add_transaction_screen import AddTransactionScreen
from screens.reports_screen import ReportsScreen

# Set window size for desktop testing
Window.size = (400, 700)

class ExpenseGalaxyApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "DeepPurple"
        self.db = Database()
        self.current_user = None
        
    def build(self):
        self.title = "Expense Galaxy"
        sm = ScreenManager(transition=FadeTransition())
        
        # Add all screens
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(DashboardScreen(name='dashboard'))
        sm.add_widget(GalaxyScreen(name='galaxy'))
        sm.add_widget(AddTransactionScreen(name='add_transaction'))
        sm.add_widget(ReportsScreen(name='reports'))
        
        return sm
    
    def show_dialog(self, title, text):
        dialog = MDDialog(
            title=title,
            text=text,
            buttons=[
                MDFlatButton(
                    text="OK",
                    on_release=lambda x: dialog.dismiss()
                )
            ]
        )
        dialog.open()
    
    def logout(self):
        self.current_user = None
        self.root.current = 'login'
        
    def on_stop(self):
        self.db.close()

if __name__ == '__main__':
    ExpenseGalaxyApp().run()