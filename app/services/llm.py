from app.core.config import settings
import requests


class LLMService:

    @staticmethod
    def generate(prompt: str) -> str:
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False,
            "think": False,
        }

        try:
            response = requests.post(
                settings.OLLAMA_URL,
                json=payload,
                timeout=settings.OLLAMA_TIMEOUT,
            )
            response.raise_for_status()

            return response.json()["response"].strip()

        except requests.RequestException as exc:
            raise RuntimeError(
                "Failed to communicate with the Ollama server."
            ) from exc