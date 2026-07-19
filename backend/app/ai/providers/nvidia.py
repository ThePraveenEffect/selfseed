import httpx

from app.ai.providers.base import BaseAIProvider
from app.core.config import settings


class NvidiaProvider(BaseAIProvider):

    BASE_URL = "https://integrate.api.nvidia.com/v1/chat/completions"

    async def generate(self, prompt: str) -> str:

        async with httpx.AsyncClient(timeout=60) as client:

            response = await client.post(
                self.BASE_URL,
                headers={
                    "Authorization": f"Bearer {settings.NVIDIA_API_KEY}"
                },
                json={
                    "model": "meta/llama-3.1-70b-instruct",
                    "messages": [
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ]
                }
            )

        response.raise_for_status()

        return response.json()["choices"][0]["message"]["content"]