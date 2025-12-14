import httpx
import json
import logging
from typing import Optional, List, Dict
from config import config

logger = logging.getLogger(__name__)

class DeepSeekClient:
    def __init__(self):
        self.api_key = config.DEEPSEEK_API_KEY
        self.api_url = config.DEEPSEEK_API_URL
        self.model = config.MODEL
        self.max_tokens = config.MAX_TOKENS
        self.temperature = config.TEMPERATURE
        self.client = httpx.AsyncClient(timeout=30.0)
        
    async def generate_response(
        self,
        message: str,
        system_message: Optional[str] = None,
        history: Optional[List[Dict]] = None
    ) -> str:
       
        
        messages = []
        
        
        if system_message:
            messages.append({"role": "system", "content": system_message})
        
        
        if history:
            messages.extend(history)

        messages.append({"role": "user", "content": message})
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": self.max_tokens,
            "temperature": self.temperature,
            "stream": False
        }
        
        try:
            response = await self.client.post(
                self.api_url,
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                data = response.json()
                return data["choices"][0]["message"]["content"]
            else:
                logger.error(f"DeepSeek API Error: {response.status_code} - {response.text}")
                return f"⚠️ Ошибка API: {response.status_code}"
                
        except httpx.TimeoutException:
            return "⏳ Таймаут запроса. Попробуйте позже."
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            return "❌ Произошла непредвиденная ошибка."
    
    async def close(self):
        await self.client.aclose()



deepseek_client = DeepSeekClient()