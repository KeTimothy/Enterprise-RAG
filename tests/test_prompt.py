from app.services.prompt_builder import PromptBuilder

chunks = [
    "Employees receive 14 days of annual leave.",
    "Annual leave must be approved by the manager."
]

prompt = PromptBuilder.build_prompt(
    question="How many annual leave days do employees get?",
    context_chunks=chunks
)

print(prompt)