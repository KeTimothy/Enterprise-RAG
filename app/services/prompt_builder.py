class PromptBuilder:
    FALLBACK_MESSAGE = (
        "I couldn't find that information in the provided documents."
    )

    @staticmethod
    def build_prompt(question: str, context_chunks: list[str]) -> str:
        context = "\n\n".join(context_chunks)

        return f"""
You are a helpful enterprise assistant.

Answer the user's question using ONLY the provided context.

If the answer cannot be found in the context, say:
"{PromptBuilder.FALLBACK_MESSAGE}"

Context:
---------
{context}

Question:
{question}

Answer:
""".strip()