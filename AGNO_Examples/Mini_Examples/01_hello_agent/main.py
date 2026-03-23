from typing import Iterator

from agno.agent import Agent, RunOutput   
from agno.agent import RunOutputEvent, RunEvent
from agno.models.ollama import Ollama
from agno.utils.pprint import pprint_run_response
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

agent = Agent(
    model=Ollama(id=os.getenv("OLLAMA_MODEL"), host=os.getenv("OLLAMA_BASE_URL")),
    markdown=True)

# if __name__ == "__main__":
#     # agent.print_response("Give me one horror story", stream=True)
    
stream: Iterator[RunOutputEvent] = agent.run("Trending products", stream=True, stream_events=True)
for chunk in stream:
    if chunk.event == RunEvent.run_content:
        print(chunk.content)
        
stream = agent.run("Trending products", stream=True, stream_events=True)

# for chunk in stream:
#     if chunk.event == RunEvent.run_content:
#         print(f"Content: {chunk.content}")
#     elif chunk.event == RunEvent.tool_call_started:
#         print(f"Tool call started: {chunk.tool.tool_name}")
#     elif chunk.event == RunEvent.reasoning_step:
#         print(f"Reasoning step: {chunk.reasoning_content}")

# response : RunOutput =  agent.run("Give me one horror story")
    
# pprint_run_response(response, markdown=True)
