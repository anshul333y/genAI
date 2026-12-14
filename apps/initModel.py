from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

defaultModel = "google_genai:gemini-3.5-flash-lite"


def llm(model=defaultModel):
    return init_chat_model(
        model=model,
        streaming=True,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )
