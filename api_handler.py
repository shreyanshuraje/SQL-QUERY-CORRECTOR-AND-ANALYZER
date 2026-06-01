import os
from openai import OpenAI
from config import Config
import json

class APIHandler:
    def __init__(self):
        self.api_key = Config.get_api_key()
        self.base_url = Config.NVIDIA_API_BASE_URL
        self.model = Config.PRIMARY_MODEL
        
        if self.api_key:
            self.client = OpenAI(
                api_key=self.api_key,
                base_url=self.base_url
            )
        else:
            self.client = None

    def _get_system_prompt(self):
        return """You are an expert SQL analyzer and teacher.
Your job is to:
1. Detect SQL syntax errors
2. Detect logical SQL mistakes
3. Correct SQL queries
4. Explain corrections clearly
5. Generate alternative SQL solutions
6. Analyze query performance
7. Teach SQL concepts in beginner-friendly language
8. Provide optimization tips
9. Explain every SQL clause
10. Always return structured responses.
"""

    def generate_response(self, prompt, temperature=0.2, max_tokens=2048, response_format=None):
        if not self.client:
            return {"error": "API Key is missing. Please configure NVIDIA_API_KEY in the .env file."}
        
        try:
            messages = [
                {"role": "system", "content": self._get_system_prompt()},
                {"role": "user", "content": prompt}
            ]
            
            # OpenAI python package v1.x syntax
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
            
            content = response.choices[0].message.content
            return {"success": True, "data": content}
            
        except Exception as e:
            return {"error": f"API Request failed: {str(e)}"}
