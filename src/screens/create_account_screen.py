from kivymd.uix.screen import MDScreen
from kivymd.app import MDApp


class CreateAccountScreen(MDScreen):
    def on_create_button(self):
        app = MDApp.get_running_app()
        app.create_account()
    
    def go_to_login(self):
        self.manager.current = 'login'