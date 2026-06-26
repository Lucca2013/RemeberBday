from kivymd.uix.screen import MDScreen
from kivymd.app import MDApp

class LoginScreen(MDScreen):
    def on_login_button(self):
        app = MDApp.get_running_app()
        app.login()
    
    def go_to_create_account(self):
        self.manager.current = 'createAccount'