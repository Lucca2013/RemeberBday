import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    API_BASE_URL = "https://rememberbday-api.shardweb.app//api"
    SESSION_FILE = 'session/session.json'
    REQUEST_TIMEOUT = 10