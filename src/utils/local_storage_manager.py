import json
import os
from kivy.utils import platform
from datetime import date, datetime

class LocalStorageManager:
    def __init__(self):
        self.session_file = self.get_storage_path()

        self._ensure_session_file()
    
    def get_storage_path(self):        
        if platform == 'android':
            from android.storage import app_storage_path
            return os.path.join(app_storage_path(), "local_storage.json")
        else:
            from kivy.app import App
            try:
                return os.path.join(App.get_running_app().user_data_dir, "local_storage.json")
            except:
                return os.path.abspath("local_storage.json")

    def load_data(self):
        if os.path.exists(self.session_file):
            with open(self.session_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {"session": "False", "token": "", "notification_history": {}}
    
    def save_notification_history(self, name):
        data = self.load_data()
        if name not in data["notification_history"]:
            data["notification_history"][name] = str(date.today())
            try:
                with open(self.session_file, 'w', encoding='utf-8') as file:
                    json.dump(data, file, indent=4, ensure_ascii=False) 
            except Exception as e:
                print(f"Error saving history: {e}")

    def save_all_data(self, data):
        with open(self.session_file, 'w', encoding='utf-8') as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def clean_old_history(self):
        data = self.load_data()
        today = str(date.today())
        history = data.get("notification_history", {})
        
        new_history = {k: v for k, v in history.items() if v == today}
        
        if len(new_history) != len(history):
            data["notification_history"] = new_history
            self.save_all_data(data)
    
    def _ensure_session_file(self):
        try:
            os.makedirs(os.path.dirname(self.session_file), exist_ok=True)

            if not os.path.exists(self.session_file):
                data = {
                    "session": "False",
                    "token": "",
                    "notification_history": {}
                }

                with open(self.session_file, "w", encoding="utf-8") as file:
                    json.dump(data, file, indent=4, ensure_ascii=False)

        except Exception as e:
            print(f"Error creating session file: {e}")

    def verify_session(self):
        try:
            with open(self.session_file, 'r', encoding='utf-8') as file:
                session = json.load(file)

            if session.get('session') == 'True' and session.get('token'):
                return {'is_valid': True, 'token': session['token']}

            return {'is_valid': False, 'token': None}

        except (FileNotFoundError, json.JSONDecodeError):
            return {'is_valid': False, 'token': None}

    def save_session(self, token):
        session = self.load_data()

        data = {
            'session': 'True',
            'token': token,
            "notification_history": session["notification_history"]
        }

        try:
            with open(self.session_file, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

        except Exception as e:
            print(f"Error saving session: {e}")

    def clear_session(self):
        data = {
            'session': 'False',
            'token': '',
            'notification_history': {}
        }

        try:
            with open(self.session_file, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

        except Exception as e:
            print(f"Error clearing session: {e}")
