"""A LangChain agent that looks a rate, a licence or a retirement date up before it answers."""
import os
import sys

from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain_changedon import get_tools

MODEL = os.environ.get("MODEL", "ollama:qwen3:1.7b")
QUESTION = "I have 4.00 percent for the ECB deposit facility rate. Is it still right?"
TOOLS = ["check_reference_value"]  # also: list_scheduled_changes, check_entity_status
PROMPT = "Look the fact up with a tool before you answer. Give the value in force, the day it runs from, the value before and the cite url."
LOCAL_OPTIONS = {"temperature": 0, "num_ctx": 16384, "reasoning": False}


def main():
    options = LOCAL_OPTIONS if MODEL.startswith("ollama:") else {}
    agent = create_agent(init_chat_model(MODEL, **options), get_tools(TOOLS), system_prompt=PROMPT)
    question = " ".join(sys.argv[1:]) or QUESTION
    messages = agent.invoke({"messages": [("user", question)]})["messages"]
    lookups = [message for message in messages if message.type == "tool"]
    for message in lookups:
        print(f"{message.name} [{message.status}]: {message.text[:300]}")
    print(f"\n{question}\n{messages[-1].text}")
    if not any(message.status == "success" for message in lookups):
        sys.exit("The model answered without a successful lookup.")


if __name__ == "__main__":
    main()
