import httpx

from app.ai.providers.base import BaseAIProvider

from app.core.config import settings


class MistralProvider(BaseAIProvider):
    BASE_URL = "https://api.mistral.ai/v1/chat/completions"

    async def generate(self, prompt: str) -> str:
        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(
                self.BASE_URL,
                headers={
                    "Authorization": f"Bearer {settings.MISTRAL_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "model": "mistral-small-latest",
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt,
                        }
                    ],
                    "temperature": 0.2,
                    "response_format": {
                        "type": "json_object"
                    },
                },
            )

            response.raise_for_status()

            data = response.json()

            return data["choices"][0]["message"]["content"]