import requests
from config import Config
import json

class APIClient:
    def __init__(self):
        self.base_url = Config.API_BASE_URL
        self.token = None
        self.timeout = Config.REQUEST_TIMEOUT
    
    def set_token(self, token):
        self.token = token
    
    def clear_token(self):
        self.token = None
        try:
            with open('session/session.json', 'w') as file:
                json.dump({
                    "session": "False",
                    "token": ""
                }, file)
        except FileNotFoundError:
            pass
    
    def _get_headers(self):
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'RememberBdayApp/1.0'
        }
        if self.token:
            headers['Authorization'] = f'Bearer {self.token}'
        return headers

    
    def _handle_response(self, response):
        if not response.text:
            return {
                'success': response.status_code in (200, 201, 204),
                'message': 'Empty response from server'
            }

        try:
            data = response.json()
        except ValueError:
            return {
                'success': False,
                'message': response.text  # HTML
            }

        # JSON
        if response.status_code in (200, 201):
            return {'success': True, **data}

        return {
            'success': False,
            'message': data.get('message', 'Request failed')
        }

    
    def register(self, username, password):
        try:
            response = requests.post(
                f'{self.base_url}/auth/register',
                headers=self._get_headers(),
                json={'username': username, 'password': password},
                timeout=self.timeout
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            return {'success': False, 'message': f'Connection error: {str(e)}'}
    
    def login(self, username, password, firebase_id):
        try:
            response = requests.post(
                f'{self.base_url}/auth/login',
                headers=self._get_headers(),
                json={'username': username, 'password': password, 'firebase_id': firebase_id},
                timeout=self.timeout
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            return {'success': False, 'message': f'Connection error: {str(e)}'}
    
    def verify_token(self):
        try:
            response = requests.post(
                f'{self.base_url}/auth/verify',
                json={'token': self.token},
                timeout=self.timeout
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            return {'success': False, 'message': f'Connection error: {str(e)}'}
    
    def get_birthdays(self):
        try:
            response = requests.get(
                f'{self.base_url}/birthdays/',
                headers=self._get_headers(),
                timeout=self.timeout
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            return {'success': False, 'message': f'Connection error: {str(e)}', 'status_code': response.status_code}
    
    def create_birthday(self, name, date):
        try:
            response = requests.post(
                f'{self.base_url}/birthdays/',
                headers=self._get_headers(),
                json={'name': name, 'date': date},
                timeout=self.timeout
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            return {'success': False, 'message': f'Connection error: {str(e)}'}
    
    def update_birthday(self, birthday_id, name, date):
        try:
            response = requests.put(
                f'{self.base_url}/birthdays/{birthday_id}',
                headers=self._get_headers(),
                json={'name': name, 'date': date},
                timeout=self.timeout
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            return {'success': False, 'message': f'Connection error: {str(e)}'}
    
    def delete_birthday(self, birthday_id):
        try:
            response = requests.delete(
                f'{self.base_url}/birthdays/{birthday_id}',
                headers=self._get_headers(),
                timeout=self.timeout
            )
            return self._handle_response(response)
        except requests.exceptions.RequestException as e:
            return {'success': False, 'message': f'Connection error: {str(e)}'}