import json
from config import Config

class SessionManager:
    def __init__(self):
        self.session_file = Config.SESSION_FILE
    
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
        data = {
            'session': 'True',
            'token': token
        }
        try:
            with open(self.session_file, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving session: {e}")
    
    def clear_session(self):
        data = {
            'session': 'False',
            'token': ''
        }
        try:
            with open(self.session_file, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error clearing session: {e}")
