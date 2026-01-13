from kivy.config import Config

Config.set('graphics', 'width', '414')
Config.set('graphics', 'height', '736')

from kivy.lang import Builder
from kivymd.app import MDApp
from kivy.clock import Clock
from threading import Thread

from src.api.api_client import APIClient
from src.utils.session_manager import SessionManager

from src.screens.loading_screen import LoadingScreen
from src.screens.login_screen import LoginScreen
from src.screens.create_account_screen import CreateAccountScreen
from src.screens.home_screen import HomeScreen

class RememberBdayApp(MDApp):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.token = None
        self.api_client = APIClient()
        self.session_manager = SessionManager()
    
    def build(self):
        self.root = Builder.load_file('main.kv')
        Clock.schedule_once(self.after_build, 0)
        return self.root
    
    def after_build(self, *args):
        self.root.current = "loading"
        Thread(target=self.verify_session_thread).start()
    
    def verify_session_thread(self):
        session_status = self.session_manager.verify_session()
        Clock.schedule_once(lambda dt: self.finish_verification(session_status))
    
    def finish_verification(self, session_status):
        if session_status['is_valid']:
            self.token = session_status['token']
            self.api_client.set_token(self.token)
            self.get_home_screen().load_birthdays()
            self.root.current = 'home'
        else:
            self.root.current = 'login'
    
    def get_login_screen(self):
        return self.root.get_screen('login')
    
    def get_create_account_screen(self):
        return self.root.get_screen('createAccount')
    
    def get_home_screen(self):
        return self.root.get_screen('home')
    
    def create_account(self):
        screen = self.get_create_account_screen()
        username = screen.ids.username.text
        password = screen.ids.password.text
        
        if not username or not password:
            screen.ids.createAccountError.text = "Please fill all the fields"
            return
        
        Thread(target=self._create_account_thread, args=(username, password)).start()
    
    def _create_account_thread(self, username, password):
        result = self.api_client.register(username, password)
        Clock.schedule_once(lambda dt: self._handle_create_account(result))
    
    def _handle_create_account(self, result):
        screen = self.get_create_account_screen()
        if result['success']:
            self.root.current = 'login'
        else:
            screen.ids.createAccountError.text = result.get('message', 'Error creating account')
    
    def login(self):
        screen = self.get_login_screen()
        username = screen.ids.username.text
        password = screen.ids.password.text
        
        if not username or not password:
            screen.ids.loginError.text = "Please fill all the fields"
            return
        
        Thread(target=self._login_thread, args=(username, password)).start()
    
    def _login_thread(self, username, password):
        result = self.api_client.login(username, password)
        Clock.schedule_once(lambda dt: self._handle_login(result))
    
    def _handle_login(self, result):
        screen = self.get_login_screen()
        if result['success']:
            self.token = result['token']
            self.api_client.set_token(self.token)
            self.session_manager.save_session(self.token)
            self.root.current = 'home'
            self.get_home_screen().load_birthdays()
        else:
            screen.ids.loginError.text = result.get('message', 'Username or password wrong!')
    
    def logout(self):
        self.session_manager.clear_session()
        self.token = None
        self.api_client.clear_token()
        self.root.current = 'login'


if __name__ == '__main__':
    RememberBdayApp().run()
