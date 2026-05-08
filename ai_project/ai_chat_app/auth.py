import hashlib
from kivy.uix.screenmanager import Screen
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDRaisedButton
from kivymd.uix.textfield import MDTextField
from database import create_user, authenticate_user

class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = MDBoxLayout(orientation='vertical', padding=20, spacing=10)
        self.username = MDTextField(hint_text="Username")
        self.password = MDTextField(hint_text="Password", password=True)
        self.login_btn = MDRaisedButton(text="Login", on_release=self.login)
        layout.add_widget(self.username)
        layout.add_widget(self.password)
        layout.add_widget(self.login_btn)
        self.add_widget(layout)

    def login(self, instance):
        print("Login button clicked")
        self.manager.current = 'chat'
        print("Switched to chat")