def build_prompt(topic: str) -> str:
    return f"""
You are an expert tutor.
Explain in simple English.

Topic: {topic}

1. Definition
2. Step-by-step explanation
3. Example
4. Summary
"""
