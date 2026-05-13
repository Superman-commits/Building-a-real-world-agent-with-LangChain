from langchain.chat_models import init_chat_model
from config.secrets import GEMINI_API_KEY

model = init_chat_model(
    "gemini-2.5-flash",
    model_provider="google-genai",
    temperature=0.5,
    timeout=600,
    max_tokens=25000,
    streaming=True
)