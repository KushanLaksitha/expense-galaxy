# screens/add_transaction_screen.py
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton, MDIconButton, MDFlatButton
from kivymd.uix.menu import MDDropdownMenu
from kivymd.uix.pickers import MDDatePicker
from kivy.app import App
from datetime import datetime

class AddTransactionScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.transaction_type = 'expense'  # 'expense' or 'income'
        self.selected_category = None
        self.selected_date = datetime.now().date()
        self.categories = []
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
            text='Add Transaction 💫',
            font_size='20sp',
            size_hint=(1, 1)
        )
        
        top_bar.add_widget(back_btn)
        top_bar.add_widget(title_label)
        
        # Scroll view for form
        scroll = ScrollView(
            size_hint=(1, None),
            height=600,
            pos_hint={'center_x': 0.5, 'top': 0.88}
        )
        
        form_layout = BoxLayout(
            orientation='vertical',
            size_hint=(0.9, None),
            spacing=15,
            padding=[20, 10]
        )
        form_layout.bind(minimum_height=form_layout.setter('height'))
        
        # Transaction type selector
        type_container = BoxLayout(
            orientation='horizontal',
            size_hint=(1, None),
            height=60,
            spacing=10
        )
        
        self.expense_btn = MDRaisedButton(
            text='Expense',
            size_hint=(0.5, 1),
            md_bg_color=(1, 0.42, 0.42, 1),
            on_release=lambda x: self.set_transaction_type('expense')
        )
        
        self.income_btn = MDFlatButton(
            text='Income',
            size_hint=(0.5, 1),
            on_release=lambda x: self.set_transaction_type('income')
        )
        
        type_container.add_widget(self.expense_btn)
        type_container.add_widget(self.income_btn)
        
        # Amount field
        self.amount_field = MDTextField(
            hint_text='Amount',
            icon_left='currency-usd',
            input_filter='float',
            size_hint=(1, None),
            height=50
        )
        
        # Category selector (only for expenses)
        self.category_btn = MDRaisedButton(
            text='Select Category',
            size_hint=(1, None),
            height=50,
            md_bg_color=(0.3, 0.3, 0.4, 1),
            on_release=self.show_category_menu
        )
        
        # Source field (only for income)
        self.source_field = MDTextField(
            hint_text='Income Source',
            icon_left='briefcase',
            size_hint=(1, None),
            height=50
        )
        self.source_field.opacity = 0
        self.source_field.disabled = True
        
        # Date selector
        self.date_btn = MDRaisedButton(
            text=f'Date: {self.selected_date.strftime("%Y-%m-%d")}',
            size_hint=(1, None),
            height=50,
            md_bg_color=(0.3, 0.3, 0.4, 1),
            on_release=self.show_date_picker
        )
        
        # Notes field
        self.notes_field = MDTextField(
            hint_text='Notes (optional)',
            icon_left='note',
            multiline=True,
            size_hint=(1, None),
            height=100
        )
        
        # Add transaction button
        add_btn = MDRaisedButton(
            text='Add Transaction',
            size_hint=(1, None),
            height=60,
            md_bg_color=(0.3, 0.8, 0.5, 1),
            font_size='18sp',
            on_release=self.add_transaction
        )
        
        # Add all widgets to form
        form_layout.add_widget(type_container)
        form_layout.add_widget(self.amount_field)
        form_layout.add_widget(self.category_btn)
        form_layout.add_widget(self.source_field)
        form_layout.add_widget(self.date_btn)
        form_layout.add_widget(self.notes_field)
        form_layout.add_widget(add_btn)
        
        scroll.add_widget(form_layout)
        
        self.layout.add_widget(top_bar)
        self.layout.add_widget(scroll)
        
        self.add_widget(self.layout)
    
    def on_enter(self):
        self.load_categories()
    
    def load_categories(self):
        app = App.get_running_app()
        self.categories = app.db.get_categories()
    
    def set_transaction_type(self, t_type):
        self.transaction_type = t_type
        
        if t_type == 'expense':
            self.expense_btn.md_bg_color = (1, 0.42, 0.42, 1)
            self.income_btn.md_bg_color = (0.3, 0.3, 0.4, 1)
            self.category_btn.opacity = 1
            self.category_btn.disabled = False
            self.source_field.opacity = 0
            self.source_field.disabled = True
        else:
            self.income_btn.md_bg_color = (0.3, 0.8, 0.5, 1)
            self.expense_btn.md_bg_color = (0.3, 0.3, 0.4, 1)
            self.category_btn.opacity = 0
            self.category_btn.disabled = True
            self.source_field.opacity = 1
            self.source_field.disabled = False
    
    def show_category_menu(self, instance):
        menu_items = []
        for category in self.categories:
            menu_items.append({
                "text": category['category_name'],
                "viewclass": "OneLineListItem",
                "on_release": lambda x=category: self.select_category(x)
            })
        
        self.category_menu = MDDropdownMenu(
            caller=instance,
            items=menu_items,
            width_mult=4
        )
        self.category_menu.open()
    
    def select_category(self, category):
        self.selected_category = category
        self.category_btn.text = category['category_name']
        self.category_menu.dismiss()
    
    def show_date_picker(self, instance):
        date_picker = MDDatePicker()
        date_picker.bind(on_save=self.on_date_selected)
        date_picker.open()
    
    def on_date_selected(self, instance, value, date_range):
        self.selected_date = value
        self.date_btn.text = f'Date: {value.strftime("%Y-%m-%d")}'
    
    def add_transaction(self, instance):
        app = App.get_running_app()
        
        # Validate amount
        try:
            amount = float(self.amount_field.text)
            if amount <= 0:
                raise ValueError()
        except:
            app.show_dialog('Error', 'Please enter a valid amount')
            return
        
        # Add transaction based on type
        if self.transaction_type == 'expense':
            if not self.selected_category:
                app.show_dialog('Error', 'Please select a category')
                return
            
            success, message = app.db.add_expense(
                app.current_user['user_id'],
                self.selected_category['category_id'],
                amount,
                self.selected_date,
                self.notes_field.text
            )
        else:
            source = self.source_field.text if self.source_field.text else 'Other'
            success, message = app.db.add_income(
                app.current_user['user_id'],
                amount,
                source,
                self.selected_date,
                self.notes_field.text
            )
        
        if success:
            app.show_dialog('Success', message)
            self.clear_form()
            self.manager.current = 'dashboard'
        else:
            app.show_dialog('Error', message)
    
    def clear_form(self):
        self.amount_field.text = ''
        self.source_field.text = ''
        self.notes_field.text = ''
        self.selected_category = None
        self.category_btn.text = 'Select Category'
        self.selected_date = datetime.now().date()
        self.date_btn.text = f'Date: {self.selected_date.strftime("%Y-%m-%d")}'
    
    def update_bg(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def go_back(self, instance):
        self.manager.current = 'dashboard'