from kivy.config import Config

Config.set('graphics', 'width', '414')
Config.set('graphics', 'height', '736')

from kivy.core.text import LabelBase
from kivy.lang import Builder
from kivymd.app import MDApp
from kivy.clock import Clock
from threading import Thread

from src.api.api_client import APIClient
from src.utils.local_storage_manager import LocalStorageManager

from src.screens.loading_screen import LoadingScreen
from src.screens.login_screen import LoginScreen
from src.screens.create_account_screen import CreateAccountScreen
from src.screens.home_screen import HomeScreen

from kivy.utils import platform
from kivy.core.window import Window

Window.keyboard_anim_args = {'d': .2, 't': 'in_out_expo'}
Window.softinput_mode = 'below_target'

from kivy.core.text import LabelBase
import os
from kivy.properties import DictProperty

font_path = os.path.join(os.path.dirname(__file__), "fonts", "FjallaOne-Regular.ttf")
LabelBase.register(name="FjallaOne", fn_regular=font_path)

if(platform == "android"):
    from android.permissions import request_permissions, Permission
    def request_android_permissions():
        request_permissions([
            Permission.READ_EXTERNAL_STORAGE,
            Permission.WRITE_EXTERNAL_STORAGE,
            Permission.POST_NOTIFICATIONS
        ])

class RememberBdayApp(MDApp):
    notification_data = DictProperty(rebind=True)

    def __init__(self, **kwargs):
        if platform == "android":
            request_android_permissions()

            import json
            from jnius import autoclass

            FirebaseApp = autoclass('com.google.firebase.FirebaseApp')
            FirebaseOptionsBuilder = autoclass('com.google.firebase.FirebaseOptions$Builder')
            PythonActivity = autoclass('org.kivy.android.PythonActivity')
            context = PythonActivity.mActivity

            apps = FirebaseApp.getApps(context)
            
            if apps.size() == 0:
                print("Initializing firebase")
                
                try:
                    with open("google-services.json", "r") as f:
                        config = json.load(f)
                        
                    client_info = config["client"][0]
                    project_info = config["project_info"]
                    
                    api_key = client_info["api_key"][0]["current_key"]
                    app_id = client_info["client_info"]["mobilesdk_app_id"]
                    project_id = project_info["project_id"]
                    project_number = project_info["project_number"]

                    options = FirebaseOptionsBuilder() \
                        .setApiKey(api_key) \
                        .setApplicationId(app_id) \
                        .setProjectId(project_id) \
                        .setGcmSenderId(project_number) \
                        .build()

                    FirebaseApp.initializeApp(context, options)
                    print("Firebase initialiazed with sucess")
                except Exception as e:
                    print("Error at trying to read google-services.json or initialing firebase: ", str(e))
            else:
                print("Firebase was already initialized")

            apps = FirebaseApp.getApps(context)
            print("Firebase apps:", apps.size())

        super().__init__(**kwargs)
        self.token = None
        self.api_client = APIClient()
        self.local_storage_manager = LocalStorageManager()

    
    def build(self):
        self.root = Builder.load_file('main.kv')
        Clock.schedule_once(self.after_build, 0)
        return self.root
    
    def after_build(self, *args):
        self.root.current = "loading"
        Thread(target=self.verify_session_thread).start()
    
    def verify_session_thread(self):
        session_status = self.local_storage_manager.verify_session()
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
        
        token_task = None

        if platform == "android": 
            try:
                from jnius import autoclass
                
                FirebaseMessaging = autoclass('com.google.firebase.messaging.FirebaseMessaging')
                messaging_instance = FirebaseMessaging.getInstance()
                token_task = messaging_instance.getToken()
                print("Firebase token_task capturada com sucesso na Main Thread.")
            except Exception as e:
                print("Erro ao obter a instância do token_task na Main Thread:", str(e))
                token_task = None
        
        Thread(target=self._login_thread, args=(username, password, token_task)).start()
    
    def _login_thread(self, username, password, token_task):
        firebase_token = None

        if platform == "android" and token_task is not None:
            try:
                import time
                print("Aguardando a conclusão da Task do Firebase em Background...")
                
                start_time = time.time()
                while not token_task.isComplete():
                    time.sleep(0.2)
                    if time.time() - start_time > 10:
                        print("Timeout atingido ao esperar pelo Token do Firebase.")
                        break

                if token_task.isComplete():
                    if token_task.isSuccessful():
                        firebase_token = str(token_task.getResult())
                        print("FCM Token extraído com sucesso:", firebase_token)
                    else:
                        exception = token_task.getException()
                        error_msg = str(exception.getMessage()) if exception else "Unknown Error"
                        print("A Task do Firebase completou, mas falhou:", error_msg)
            
            except Exception as e:
                print("Erro crítico ao processar token_task em background:", str(e))
                firebase_token = None

        print(f"Iniciando requisição de login na API. Firebase Token enviado: {firebase_token}")
        result = self.api_client.login(username, password, firebase_token)
        Clock.schedule_once(lambda dt: self._handle_login(result))
    
    def _handle_login(self, result):
        screen = self.get_login_screen()
        if result['success']:
            self.token = result['token']
            self.api_client.set_token(self.token)
            self.local_storage_manager.save_session(self.token)
            self.root.current = 'home'
            self.get_home_screen().load_birthdays()
        else:
            screen.ids.loginError.text = result.get('message', 'Username or password wrong!')
    
    def logout(self):
        self.local_storage_manager.clear_session()
        self.token = None
        self.api_client.clear_token()
        self.root.current = 'login'


if __name__ == '__main__':
    RememberBdayApp().run()
