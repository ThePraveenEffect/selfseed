import traceback

from app.ai.providers.groq import GroqProvider
from app.ai.providers.nvidia import NvidiaProvider
from app.ai.providers.mistral import MistralProvider
from app.core.config import settings


class AIClient:

    def __init__(self):

        self.providers = []

        # Highest priority
        if settings.GROQ_API_KEY:
            self.providers.append(GroqProvider())
        
        if settings.MISTRAL_API_KEY:
            self.providers.append(MistralProvider())

        if settings.NVIDIA_API_KEY:
            self.providers.append(NvidiaProvider())

    async def generate(self, prompt: str) -> str:

        if not self.providers:
            raise RuntimeError("No AI providers configured.")

        errors = []

        for provider in self.providers:

            provider_name = provider.__class__.__name__

            print(f"\nTrying {provider_name}")

            try:
                result = await provider.generate(prompt)

                if not result:
                    raise RuntimeError("Empty response")

                print(f"{provider_name} SUCCESS")

                return result

            except Exception as e:

                print("=" * 60)
                print(f"{provider_name} FAILED")
                traceback.print_exc()
                print("=" * 60)

                errors.append(f"{provider_name}: {repr(e)}")

                # continue to next provider
                continue

        raise RuntimeError(
            "All providers failed\n\n"
            + "\n".join(errors)
        )