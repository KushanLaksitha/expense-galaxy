# screens/reports_screen.py
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.graphics import Color, Rectangle, RoundedRectangle
from kivymd.uix.button import MDIconButton
from kivy.app import App
from datetime import datetime

class ReportsScreen(Screen):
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
            pos_hint={'top': 1}
        )
        
        back_btn = MDIconButton(
            icon='arrow-left',
            on_release=self.go_back
        )
        
        title_label = Label(
            text='Financial Reports 📊',
            font_size='20sp',
            size_hint=(1, 1)
        )
        
        top_bar.add_widget(back_btn)
        top_bar.add_widget(title_label)
        
        # Scroll view for reports
        self.scroll = ScrollView(
            size_hint=(1, None),
            height=600,
            pos_hint={'center_x': 0.5, 'top': 0.88}
        )
        
        self.reports_container = BoxLayout(
            orientation='vertical',
            size_hint=(0.9, None),
            spacing=15,
            padding=[20, 10]
        )
        self.reports_container.bind(minimum_height=self.reports_container.setter('height'))
        
        self.scroll.add_widget(self.reports_container)
        
        self.layout.add_widget(top_bar)
        self.layout.add_widget(self.scroll)
        
        self.add_widget(self.layout)
    
    def on_enter(self):
        self.generate_reports()
    
    def generate_reports(self):
        app = App.get_running_app()
        if not app.current_user:
            return
        
        self.reports_container.clear_widgets()
        
        current_month = datetime.now().strftime('%Y-%m')
        month_name = datetime.now().strftime('%B %Y')
        
        # Monthly summary
        total_income = app.db.get_total_income(app.current_user['user_id'], current_month)
        total_expenses = app.db.get_total_expenses(app.current_user['user_id'], current_month)
        balance = total_income - total_expenses
        
        # Add month header
        month_header = Label(
            text=f'[color=9C27B0]{month_name}[/color]',
            markup=True,
            font_size='24sp',
            size_hint=(1, None),
            height=50
        )
        self.reports_container.add_widget(month_header)
        
        # Add summary cards
        summary_grid = GridLayout(
            cols=1,
            size_hint=(1, None),
            spacing=10,
            height=240
        )
        
        summary_grid.add_widget(self.create_summary_card(
            'Total Income', f'${total_income:.2f}', (0.3, 0.8, 0.5, 1)
        ))
        summary_grid.add_widget(self.create_summary_card(
            'Total Expenses', f'${total_expenses:.2f}', (1, 0.42, 0.42, 1)
        ))
        summary_grid.add_widget(self.create_summary_card(
            'Net Balance', f'${balance:.2f}', 
            (0.3, 0.8, 0.5, 1) if balance >= 0 else (1, 0.42, 0.42, 1)
        ))
        
        self.reports_container.add_widget(summary_grid)
        
        # Category breakdown
        category_header = Label(
            text='[color=FFFFFF]Category Breakdown[/color]',
            markup=True,
            font_size='18sp',
            size_hint=(1, None),
            height=40
        )
        self.reports_container.add_widget(category_header)
        
        expenses_by_category = app.db.get_expenses_by_category(
            app.current_user['user_id'],
            current_month
        )
        
        if expenses_by_category:
            for category in expenses_by_category:
                percentage = (category['total'] / total_expenses * 100) if total_expenses > 0 else 0
                self.reports_container.add_widget(
                    self.create_category_row(
                        category['category_name'],
                        category['total'],
                        percentage,
                        category['planet_color']
                    )
                )
        else:
            no_data = Label(
                text='No expenses recorded this month',
                size_hint=(1, None),
                height=50,
                color=(0.7, 0.7, 0.8, 1)
            )
            self.reports_container.add_widget(no_data)
        
        # Recent transactions
        recent_header = Label(
            text='[color=FFFFFF]Recent Transactions[/color]',
            markup=True,
            font_size='18sp',
            size_hint=(1, None),
            height=40
        )
        self.reports_container.add_widget(recent_header)
        
        recent_expenses = app.db.get_recent_expenses(app.current_user['user_id'], 10)
        
        for expense in recent_expenses:
            self.reports_container.add_widget(
                self.create_transaction_row(expense)
            )
    
    def create_summary_card(self, title, amount, color):
        card = FloatLayout(size_hint=(1, None), height=70)
        
        with card.canvas.before:
            Color(*color)
            self.card_rect = RoundedRectangle(
                pos=card.pos,
                size=card.size,
                radius=[10]
            )
        
        card.bind(pos=lambda w, v: setattr(self.card_rect, 'pos', v))
        card.bind(size=lambda w, v: setattr(self.card_rect, 'size', v))
        
        title_label = Label(
            text=title,
            font_size='14sp',
            pos_hint={'x': 0.05, 'center_y': 0.65},
            size_hint=(0.5, None),
            height=20,
            halign='left'
        )
        title_label.bind(size=title_label.setter('text_size'))
        
        amount_label = Label(
            text=amount,
            font_size='20sp',
            bold=True,
            pos_hint={'right': 0.95, 'center_y': 0.5},
            size_hint=(0.5, None),
            height=30,
            halign='right'
        )
        amount_label.bind(size=amount_label.setter('text_size'))
        
        card.add_widget(title_label)
        card.add_widget(amount_label)
        
        return card
    
    def create_category_row(self, name, amount, percentage, color):
        row = FloatLayout(size_hint=(1, None), height=60)
        
        with row.canvas.before:
            Color(0.1, 0.1, 0.2, 1)
            self.row_rect = RoundedRectangle(
                pos=row.pos,
                size=row.size,
                radius=[8]
            )
        
        row.bind(pos=lambda w, v: setattr(self.row_rect, 'pos', v))
        row.bind(size=lambda w, v: setattr(self.row_rect, 'size', v))
        
        # Color indicator
        color_hex = color.lstrip('#')
        r = int(color_hex[0:2], 16) / 255
        g = int(color_hex[2:4], 16) / 255
        b = int(color_hex[4:6], 16) / 255
        
        with row.canvas:
            Color(r, g, b, 1)
            RoundedRectangle(
                pos=(row.x + 10, row.y + 15),
                size=(5, 30),
                radius=[2]
            )
        
        name_label = Label(
            text=name,
            font_size='14sp',
            pos_hint={'x': 0.08, 'center_y': 0.65},
            size_hint=(0.5, None),
            height=20,
            halign='left'
        )
        name_label.bind(size=name_label.setter('text_size'))
        
        percentage_label = Label(
            text=f'{percentage:.1f}%',
            font_size='12sp',
            pos_hint={'x': 0.08, 'center_y': 0.35},
            size_hint=(0.5, None),
            height=15,
            color=(0.7, 0.7, 0.8, 1),
            halign='left'
        )
        percentage_label.bind(size=percentage_label.setter('text_size'))
        
        amount_label = Label(
            text=f'${amount:.2f}',
            font_size='16sp',
            bold=True,
            pos_hint={'right': 0.95, 'center_y': 0.5},
            size_hint=(0.4, None),
            height=30,
            halign='right'
        )
        amount_label.bind(size=amount_label.setter('text_size'))
        
        row.add_widget(name_label)
        row.add_widget(percentage_label)
        row.add_widget(amount_label)
        
        return row
    
    def create_transaction_row(self, transaction):
        row = FloatLayout(size_hint=(1, None), height=60)
        
        with row.canvas.before:
            Color(0.08, 0.08, 0.18, 1)
            self.trans_rect = RoundedRectangle(
                pos=row.pos,
                size=row.size,
                radius=[8]
            )
        
        row.bind(pos=lambda w, v: setattr(self.trans_rect, 'pos', v))
        row.bind(size=lambda w, v: setattr(self.trans_rect, 'size', v))
        
        category_label = Label(
            text=transaction['category_name'],
            font_size='14sp',
            pos_hint={'x': 0.05, 'center_y': 0.65},
            size_hint=(0.5, None),
            height=20,
            halign='left'
        )
        category_label.bind(size=category_label.setter('text_size'))
        
        date_label = Label(
            text=str(transaction['expense_date']),
            font_size='11sp',
            pos_hint={'x': 0.05, 'center_y': 0.35},
            size_hint=(0.5, None),
            height=15,
            color=(0.6, 0.6, 0.7, 1),
            halign='left'
        )
        date_label.bind(size=date_label.setter('text_size'))
        
        amount_label = Label(
            text=f'-${transaction["amount"]:.2f}',
            font_size='16sp',
            bold=True,
            pos_hint={'right': 0.95, 'center_y': 0.5},
            size_hint=(0.4, None),
            height=30,
            color=(1, 0.42, 0.42, 1),
            halign='right'
        )
        amount_label.bind(size=amount_label.setter('text_size'))
        
        row.add_widget(category_label)
        row.add_widget(date_label)
        row.add_widget(amount_label)
        
        return row
    
    def update_bg(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def go_back(self, instance):
        self.manager.current = 'dashboard'