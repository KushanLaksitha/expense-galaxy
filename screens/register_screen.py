# screens/register_screen.py
from kivy.uix.screenmanager import Screen
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton, MDFlatButton
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle
from kivy.app import App

class RegisterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()
        
    def build_ui(self):
        layout = FloatLayout()
        
        # Background
        with layout.canvas.before:
            Color(0.05, 0.05, 0.15, 1)
            self.bg_rect = Rectangle(pos=self.pos, size=self.size)
        
        self.bind(pos=self.update_bg, size=self.update_bg)
        
        # Title
        title = Label(
            text='[color=9C27B0]🚀 Join the Galaxy[/color]',
            markup=True,
            font_size='28sp',
            size_hint=(1, None),
            height=80,
            pos_hint={'center_x': 0.5, 'top': 0.95}
        )
        
        # Username field
        self.username_field = MDTextField(
            hint_text='Username',
            icon_left='account',
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.65}
        )
        
        # Email field
        self.email_field = MDTextField(
            hint_text='Email',
            icon_left='email',
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.55}
        )
        
        # Password field
        self.password_field = MDTextField(
            hint_text='Password',
            icon_left='lock',
            password=True,
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.45}
        )
        
        # Confirm password field
        self.confirm_password_field = MDTextField(
            hint_text='Confirm Password',
            icon_left='lock-check',
            password=True,
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.35}
        )
        
        # Register button
        register_btn = MDRaisedButton(
            text='Create Account',
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.23},
            md_bg_color=(0.61, 0.15, 0.69, 1),
            on_release=self.register
        )
        
        # Back button
        back_btn = MDFlatButton(
            text='Back to Login',
            size_hint=(0.8, None),
            height=50,
            pos_hint={'center_x': 0.5, 'center_y': 0.13},
            on_release=self.go_back
        )
        
        # Error label
        self.error_label = Label(
            text='',
            size_hint=(0.8, None),
            height=30,
            pos_hint={'center_x': 0.5, 'center_y': 0.05},
            color=(1, 0.3, 0.3, 1)
        )
        
        layout.add_widget(title)
        layout.add_widget(self.username_field)
        layout.add_widget(self.email_field)
        layout.add_widget(self.password_field)
        layout.add_widget(self.confirm_password_field)
        layout.add_widget(register_btn)
        layout.add_widget(back_btn)
        layout.add_widget(self.error_label)
        
        self.add_widget(layout)
    
    def update_bg(self, *args):
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def register(self, instance):
        app = App.get_running_app()
        username = self.username_field.text
        email = self.email_field.text
        password = self.password_field.text
        confirm_password = self.confirm_password_field.text
        
        if not all([username, email, password, confirm_password]):
            self.error_label.text = 'Please fill all fields'
            return
        
        if password != confirm_password:
            self.error_label.text = 'Passwords do not match'
            return
        
        if len(password) < 6:
            self.error_label.text = 'Password must be at least 6 characters'
            return
        
        success, message = app.db.register_user(username, email, password)
        
        if success:
            app.show_dialog('Success', message)
            self.clear_fields()
            self.manager.current = 'login'
        else:
            self.error_label.text = message
    
    def clear_fields(self):
        self.username_field.text = ''
        self.email_field.text = ''
        self.password_field.text = ''
        self.confirm_password_field.text = ''
        self.error_label.text = ''
    
    def go_back(self, instance):
        self.clear_fields()
        self.manager.current = 'login'