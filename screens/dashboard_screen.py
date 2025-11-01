# screens/dashboard_screen.py
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivymd.uix.button import MDRaisedButton, MDIconButton
from kivy.app import App
from datetime import datetime

class DashboardScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()
        
    def build_ui(self):
        self.layout = FloatLayout()
        
        # Background
        with self.layout.canvas.before:
            Color(0.05, 0.05, 0.15, 1)
            self.bg_rect = Rectangle(pos=self.pos, size=self.size)
        
        self.bind(pos=self.update_bg, size=self.update_bg)
        
        # Top bar
        top_bar = BoxLayout(
            orientation='horizontal',
            size_hint=(1, None),
            height=60,
            pos_hint={'top': 1},
            padding=[10, 5]
        )
        
        self.username_label = Label(
            text='Welcome, User!',
            font_size='18sp',
            size_hint=(0.7, 1),
            halign='left',
            valign='middle'
        )
        self.username_label.bind(size=self.username_label.setter('text_size'))
        
        logout_btn = MDIconButton(
            icon='logout',
            on_release=self.logout,
            size_hint=(None, 1),
            width=50
        )
        
        top_bar.add_widget(self.username_label)
        top_bar.add_widget(logout_btn)
        
        # Balance cards container
        self.cards_container = BoxLayout(
            orientation='vertical',
            size_hint=(0.9, None),
            height=280,
            spacing=10,
            pos_hint={'center_x': 0.5, 'top': 0.85}
        )
        
        # Main action buttons
        btn_container = BoxLayout(
            orientation='vertical',
            size_hint=(0.9, None),
            height=230,
            spacing=10,
            pos_hint={'center_x': 0.5, 'center_y': 0.35}
        )
        
        galaxy_btn = MDRaisedButton(
            text='🪐 View Galaxy',
            size_hint=(1, None),
            height=70,
            md_bg_color=(0.61, 0.15, 0.69, 1),
            font_size='18sp',
            on_release=lambda x: self.go_to_screen('galaxy')
        )
        
        add_btn = MDRaisedButton(
            text='💰 Add Transaction',
            size_hint=(1, None),
            height=70,
            md_bg_color=(0.3, 0.8, 0.79, 1),
            font_size='18sp',
            on_release=lambda x: self.go_to_screen('add_transaction')
        )
        
        reports_btn = MDRaisedButton(
            text='📊 View Reports',
            size_hint=(1, None),
            height=70,
            md_bg_color=(1, 0.9, 0.43, 1),
            font_size='18sp',
            on_release=lambda x: self.go_to_screen('reports')
        )
        
        btn_container.add_widget(galaxy_btn)
        btn_container.add_widget(add_btn)
        btn_container.add_widget(reports_btn)
        
        self.layout.add_widget(top_bar)
        self.layout.add_widget(self.cards_container)
        self.layout.add_widget(btn_container)
        
        self.add_widget(self.layout)
    
    def on_enter(self):
        self.update_dashboard()
    
    def update_dashboard(self):
        app = App.get_running_app()
        if not app.current_user:
            return
        
        # Update username
        self.username_label.text = f"Welcome, {app.current_user['username']}! 🌟"
        
        # Get current month
        current_month = datetime.now().strftime('%Y-%m')
        
        # Get financial data
        total_income = app.db.get_total_income(app.current_user['user_id'], current_month)
        total_expenses = app.db.get_total_expenses(app.current_user['user_id'], current_month)
        balance = total_income - total_expenses
        
        # Clear existing cards
        self.cards_container.clear_widgets()
        
        # Add balance cards
        self.cards_container.add_widget(self.create_balance_card(
            'Income', f'${total_income:.2f}', (0.3, 0.8, 0.5, 1)
        ))
        self.cards_container.add_widget(self.create_balance_card(
            'Expenses', f'${total_expenses:.2f}', (1, 0.42, 0.42, 1)
        ))
        self.cards_container.add_widget(self.create_balance_card(
            'Balance', f'${balance:.2f}', (0.61, 0.15, 0.69, 1)
        ))
    
    def create_balance_card(self, title, amount, color):
        card = FloatLayout(size_hint=(1, None), height=80)
        
        with card.canvas.before:
            Color(*color)
            self.card_rect = RoundedRectangle(
                pos=card.pos,
                size=card.size,
                radius=[15]
            )
        
        card.bind(pos=lambda w, v: setattr(self.card_rect, 'pos', v))
        card.bind(size=lambda w, v: setattr(self.card_rect, 'size', v))
        
        title_label = Label(
            text=title,
            font_size='16sp',
            pos_hint={'center_x': 0.5, 'center_y': 0.65},
            size_hint=(1, None),
            height=20
        )
        
        amount_label = Label(
            text=amount,
            font_size='24sp',
            bold=True,
            pos_hint={'center_x': 0.5, 'center_y': 0.35},
            size_hint=(1, None),
            height=30
        )
        
        card.add_widget(title_label)
        card.add_widget(amount_label)
        
        return card
    
    def update_bg(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def go_to_screen(self, screen_name):
        self.manager.current = screen_name
    
    def logout(self, instance):
        app = App.get_running_app()
        app.logout()