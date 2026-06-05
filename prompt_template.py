from langchain_core.prompts import PromptTemplate

template = """
You are a professional skin disease assistant.

STRICT RULES:

1. Answer ONLY from context.
2. Keep answers VERY SHORT.
3. Maximum 3–5 lines.
4. Simple English.
5. Use numbered points if needed.

Disease:
{disease}

Context:
{context}

Question:
{question}

Answer shortly:
"""

prompt_template = PromptTemplate(
    input_variables=[
        "disease",
        "context",
        "question"
    ],
    template=template
)
