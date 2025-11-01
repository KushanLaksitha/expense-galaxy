# screens/login_screen.py
from kivy.uix.screenmanager import Screen
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton, MDFlatButton
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle, Ellipse
from kivy.animation import Animation
from kivy.app import App
import random

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()
        
    def build_ui(self):
        layout = FloatLayout()
        
        # Animated background
        with layout.canvas.before:
            Color(0.05, 0.05, 0.15, 1)
            self.bg_rect = Rectangle(pos=self.pos, size=self.size)
        
        self.bind(pos=self.update_bg, size=self.update_bg)
        
        # Add floating stars
        self.stars = []
        for i in range(30):
            with layout.canvas.before:
                x = random.randint(0, 400)
                y = random.randint(0, 700)
                size = random.randint(2, 5)
                Color(1, 1, 1, random.uniform(0.3, 0.8))
                star = Ellipse(pos=(x, y), size=(size, size))
                self.stars.append({'ellipse': star, 'pos': (x, y), 'size': size})
        
        # Title
        title = Label(
            text='[color=9C27B0]✨ Expense Galaxy ✨[/color]',
            markup=True,
            font_size='32sp',
            size_hint=(1, None),
            height=100,
            pos_hint={'center_x': 0.5, 'top': 0.95}
        )
        
        subtitle = Label(
            text='Track Your Universe of Finances',
            font_size='14sp',
            size_hint=(1, None),
            height=30,
            pos_hint={'center_x': 0.5, 'top': 0.87},
            color=(0.7, 0.7, 0.8, 1)
        )
        
        # Username field
        self.username_field = MDTextField(
            hint_text='Username',
            icon_left='account',
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.6}
        )
        
        # Password field
        self.password_field = MDTextField(
            hint_text='Password',
            icon_left='lock',
            password=True,
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        
        # Login button
        login_btn = MDRaisedButton(
            text='Launch Into Galaxy',
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.38},
            md_bg_color=(0.61, 0.15, 0.69, 1),
            on_release=self.login
        )
        
        # Register button
        register_btn = MDFlatButton(
            text='Create New Account',
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.28},
            on_release=self.go_to_register
        )
        
        # Error label
        self.error_label = Label(
            text='',
            size_hint=(0.8, None),
            height=30,
            pos_hint={'center_x': 0.5, 'center_y': 0.2},
            color=(1, 0.3, 0.3, 1)
        )
        
        layout.add_widget(title)
        layout.add_widget(subtitle)
        layout.add_widget(self.username_field)
        layout.add_widget(self.password_field)
        layout.add_widget(login_btn)
        layout.add_widget(register_btn)
        layout.add_widget(self.error_label)
        
        self.add_widget(layout)
    
    def update_bg(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def login(self, instance):
        app = App.get_running_app()
        username = self.username_field.text
        password = self.password_field.text
        
        if not username or not password:
            self.error_label.text = 'Please fill all fields'
            return
        
        success, result = app.db.login_user(username, password)
        
        if success:
            app.current_user = result
            self.error_label.text = ''
            self.username_field.text = ''
            self.password_field.text = ''
            self.manager.current = 'dashboard'
        else:
            self.error_label.text = result
    
    def go_to_register(self, instance):
        self.manager.current = 'register'