import kivy
kivy.require('2.2.1')

from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
from auth import LoginScreen
from chat import ChatScreen

class ChatApp(MDApp):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(ChatScreen(name='chat'))
        return sm

if __name__ == '__main__':
    ChatApp().run()