import time
from typing import Dict, List, Optional
from dataclasses import dataclass
from config import config

@dataclass
class UserSession:
    history: List[Dict]
    last_activity: float
    
    def add_message(self, role: str, content: str):
        self.history.append({"role": role, "content": content})
        if len(self.history) > config.MAX_HISTORY_LENGTH * 2:  
            self.history = self.history[-(config.MAX_HISTORY_LENGTH * 2):]
        
        self.last_activity = time.time()
    
    def is_expired(self) -> bool:
        return time.time() - self.last_activity > config.SESSION_TIMEOUT

class SessionManager:
    def __init__(self):
        self.sessions: Dict[int, UserSession] = {}

    def get_session(self, user_id: int) -> UserSession:

        if user_id not in self.sessions or self.sessions[user_id].is_expired():
            self.sessions[user_id] = UserSession(history=[], last_activity=time.time())
        return self.sessions[user_id]
    
    def clear_session(self, user_id: int):
        if user_id in self.sessions:
            del self.sessions[user_id]
    
    def cleanup_expired(self):
        expired_users = [
            user_id for user_id, session in self.sessions.items()
            if session.is_expired()
        ]
        for user_id in expired_users:
            del self.sessions[user_id]



session_manager = SessionManager()