import httpx

from app.core.config import settings
from app.ai.providers.base import BaseAIProvider


class GroqProvider(BaseAIProvider):

    BASE_URL = "https://api.groq.com/openai/v1/chat/completions"

    async def generate(self, prompt: str) -> str:

        async with httpx.AsyncClient(timeout=60) as client:

            response = await client.post(
                self.BASE_URL,
                headers={
                    "Authorization": f"Bearer {settings.GROQ_API_KEY}"
                },
                json={
                    "model": "llama-3.3-70b-versatile",
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt,
                        }
                    ],
                    "temperature": 0.2,
                },
            )

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]