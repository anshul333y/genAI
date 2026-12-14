from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

defaultModel = "gemini-3.5-flash-lite"


def llm(model=defaultModel):
    return ChatGoogleGenerativeAI(
        model=model,
        streaming=True,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )
