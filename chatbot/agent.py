from openai import OpenAI, OpenAIError
from data.resources import SYSTEM_PROMPT


class ChatAgent:
    def __init__(self, api_key: str, model: str) -> None:
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def respond(self, user_message: str, history: list[list[str | None]]) -> str:
        messages: list[dict[str, str]] = [{"role": "system", "content": SYSTEM_PROMPT}]
        for pair in history:
            if len(pair) >= 1 and pair[0]:
                messages.append({"role": "user", "content": str(pair[0])})
            if len(pair) >= 2 and pair[1]:
                messages.append({"role": "assistant", "content": str(pair[1])})
        messages.append({"role": "user", "content": user_message})
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500,
            )
            return response.choices[0].message.content
        except OpenAIError as exc:
            return (
                f"Unable to reach the AI service. Please verify your API key is set correctly. "
                f"Details: {exc}"
            )
        except Exception as exc:
            return f"An unexpected error occurred: {exc}"
