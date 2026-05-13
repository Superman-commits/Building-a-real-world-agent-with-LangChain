from langchain.agents import create_agent
from config import model
from tools import fetch_text_from_url
from prompts import SYSTEM_PROMPT
from memory import checkpointer

agent = create_agent(
    model=model,
    tools=[fetch_text_from_url],
    system_prompt=SYSTEM_PROMPT,
    checkpointer=checkpointer
)