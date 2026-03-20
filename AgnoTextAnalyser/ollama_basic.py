from agno.agent import Agent, RunOutput  # noqa
from agno.models.ollama import Ollama
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()


agent = Agent(
    model=Ollama(id=os.getenv("OLLAMA_MODEL"), host=os.getenv("OLLAMA_BASE_URL")),
    markdown=True)


if __name__ == "__main__":
    # --- Sync ---
    agent.print_response("Give me one horror story", stream=True)