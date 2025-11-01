# screens/galaxy_screen.py
from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.graphics import Color, Ellipse, Line
from kivymd.uix.button import MDIconButton
from kivy.animation import Animation
from kivy.app import App
from datetime import datetime
import math
import random

class Planet:
    def __init__(self, category_name, amount, color, position, size):
        self.category_name = category_name
        self.amount = amount
        self.color = color
        self.position = position
        self.size = size
        self.orbit_angle = random.uniform(0, 360)
        self.orbit_speed = random.uniform(0.3, 0.8)

class GalaxyScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.planets = []
        self.build_ui()
        
    def build_ui(self):
        self.layout = FloatLayout()
        
        # Background
        with self.layout.canvas.before:
            Color(0.02, 0.02, 0.1, 1)
            self.bg_rect = self.layout.canvas.before.add(
                Color(0.02, 0.02, 0.1, 1)
            )
        
        # Top bar with back button
        back_btn = MDIconButton(
            icon='arrow-left',
            pos_hint={'left': 1, 'top': 1},
            on_release=self.go_back
        )
        
        # Title
        self.title_label = Label(
            text='[color=FFFFFF]Your Expense Galaxy 🌌[/color]',
            markup=True,
            font_size='20sp',
            size_hint=(1, None),
            height=60,
            pos_hint={'center_x': 0.5, 'top': 1}
        )
        
        # Info label
        self.info_label = Label(
            text='',
            font_size='14sp',
            size_hint=(1, None),
            height=40,
            pos_hint={'center_x': 0.5, 'top': 0.93},
            color=(0.7, 0.7, 0.8, 1)
        )
        
        self.layout.add_widget(back_btn)
        self.layout.add_widget(self.title_label)
        self.layout.add_widget(self.info_label)
        
        self.add_widget(self.layout)
    
    def on_enter(self):
        self.draw_galaxy()
    
    def draw_galaxy(self):
        app = App.get_running_app()
        if not app.current_user:
            return
        
        # Clear previous planets
        self.layout.canvas.remove_group('planets')
        self.planets = []
        
        # Get expense data
        current_month = datetime.now().strftime('%Y-%m')
        expenses_by_category = app.db.get_expenses_by_category(
            app.current_user['user_id'], 
            current_month
        )
        
        if not expenses_by_category:
            self.info_label.text = 'No expenses this month. Your galaxy is empty! ✨'
            return
        
        # Calculate total for sizing
        total_expenses = sum(cat['total'] for cat in expenses_by_category)
        self.info_label.text = f'Total Expenses: ${total_expenses:.2f}'
        
        # Draw central sun (represents total budget/expenses)
        center_x = 200
        center_y = 400
        
        with self.layout.canvas:
            Color(1, 0.9, 0.3, 1)
            Ellipse(pos=(center_x - 30, center_y - 30), size=(60, 60), group='planets')
            
            # Glow effect
            for i in range(3):
                alpha = 0.1 - (i * 0.03)
                size = 60 + (i * 20)
                Color(1, 0.9, 0.3, alpha)
                Ellipse(
                    pos=(center_x - size/2, center_y - size/2),
                    size=(size, size),
                    group='planets'
                )
        
        # Draw planets (expense categories)
        num_categories = len(expenses_by_category)
        angle_step = 360 / num_categories
        
        for i, category in enumerate(expenses_by_category):
            # Calculate planet size based on expense amount
            size = min(30 + (category['total'] / total_expenses) * 80, 100)
            
            # Calculate orbital position
            angle = math.radians(i * angle_step)
            orbit_radius = 150 + (i % 3) * 40
            
            x = center_x + orbit_radius * math.cos(angle)
            y = center_y + orbit_radius * math.sin(angle)
            
            # Parse color
            color_hex = category['planet_color'].lstrip('#')
            r = int(color_hex[0:2], 16) / 255
            g = int(color_hex[2:4], 16) / 255
            b = int(color_hex[4:6], 16) / 255
            
            # Draw orbit line
            with self.layout.canvas:
                Color(0.3, 0.3, 0.4, 0.3)
                Line(
                    circle=(center_x, center_y, orbit_radius),
                    width=1,
                    group='planets'
                )
            
            # Draw planet
            with self.layout.canvas:
                Color(r, g, b, 1)
                planet_ellipse = Ellipse(
                    pos=(x - size/2, y - size/2),
                    size=(size, size),
                    group='planets'
                )
                
                # Glow effect for planet
                Color(r, g, b, 0.3)
                Ellipse(
                    pos=(x - size/2 - 5, y - size/2 - 5),
                    size=(size + 10, size + 10),
                    group='planets'
                )
            
            # Add label
            planet_label = Label(
                text=f'{category["category_name"]}\n${category["total"]:.0f}',
                font_size='11sp',
                size_hint=(None, None),
                size=(size * 2, 40),
                pos=(x - size, y - size - 50),
                color=(r, g, b, 1),
                halign='center'
            )
            planet_label.bind(size=planet_label.setter('text_size'))
            self.layout.add_widget(planet_label)
            
            # Store planet data for animation
            planet = Planet(
                category['category_name'],
                category['total'],
                (r, g, b),
                (x, y),
                size
            )
            self.planets.append(planet)
        
        # Start animation
        self.animate_planets()
    
    def animate_planets(self):
        # Simple rotation animation could be added here
        pass
    
    def go_back(self, instance):
        self.manager.current = 'dashboard'