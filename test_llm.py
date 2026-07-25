from app.services.llm import LLMService

response = LLMService.generate(
    "What is the capital of Indonesia?"
)

print(response)