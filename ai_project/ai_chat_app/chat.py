from kivy.uix.screenmanager import Screen
from kivymd.uix.list import OneLineListItem
from ai_integration import get_ai_response
from database import save_message, get_history

class ChatScreen(Screen):
    def on_enter(self):
        history = get_history('test')  # Use 'test' as current user
        for msg, resp in history:
            self.ids.chat_list.add_widget(OneLineListItem(text=f"You: {msg}"))
            self.ids.chat_list.add_widget(OneLineListItem(text=f"AI: {resp}"))

    def send_message(self):
        msg = self.ids.input_field.text
        if msg:
            resp = get_ai_response(msg)
            save_message('test', msg, resp)
            self.ids.chat_list.add_widget(OneLineListItem(text=f"You: {msg}"))
            self.ids.chat_list.add_widget(OneLineListItem(text=f"AI: {resp}"))
            self.ids.input_field.text = ""

    # Voice input removed for now