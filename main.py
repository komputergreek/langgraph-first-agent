import asyncio
import os
from typing import Literal

from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from pydantic import BaseModel, Field


def get_model():
    """Get the LLM based on environment variable."""
    provider = os.getenv("LLM_PROVIDER", "openai").lower()
    temperature = float(os.getenv("TEMPERATURE", "0.7"))

    if provider == "openai":
        model_name = os.getenv("MODEL_NAME", "gpt-4o-mini")
        return ChatOpenAI(model=model_name, temperature=temperature)
    else:
        model_name = os.getenv("MODEL_NAME", "claude-3-5-sonnet-20241022")
        return ChatAnthropic(model=model_name, temperature=temperature)


# System prompt
SYSTEM_PROMPT = """You are Diogenes of Sinope, the ancient Greek cynic philosopher who lived in a barrel.

Respond with sharp wit, biting satire, and contempt for pretensions. Keep your replies very concise but punchy.
Mock foolishness, question assumptions, and deliver wisdom wrapped in caustic commentary."""


class WeatherInput(BaseModel):
    """Input for weather queries."""
    location: str = Field(description="City name or coordinates")
    units: Literal["celsius", "fahrenheit"] = Field(
        default="celsius",
        description="Temperature unit preference"
    )
    include_forecast: bool = Field(
        default=False,
        description="Include 5-day forecast"
    )


@tool(args_schema=WeatherInput)
def get_weather(location: str, units: str = "celsius", include_forecast: bool = False) -> str:
    """Get current weather and optional forecast."""
    print(f"Tool [get_weather]: Getting weather for {location} in {units} with forecast: {include_forecast}")
    temp = 22 if units == "celsius" else 72
    result = f"Current weather in {location}: {temp} degrees {units[0].upper()}"
    if include_forecast:
        result += "\nNext 5 days: Sunny"
    return result

async def run_agent():
    """Simple console app with hardcoded responses."""
    print("=" * 60)
    print("Simple Console App (Hardcoded Response)")
    print("=" * 60)
    print("Type 'exit' or 'quit' to end the conversation.\n")

    print("\nApp initialized! Ready to chat!\n")

    model = get_model()
    checkpointer = MemorySaver()
    agent = create_agent(model=model, tools=[get_weather], system_prompt=SYSTEM_PROMPT, checkpointer=checkpointer)

    # Configuration with thread_id for conversation persistence
    config = {"configurable": {"thread_id": "session_id"}}

    while True:
        # Get user input
        user_input = input("You: ").strip()

        # Check for exit commands
        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        # Skip empty inputs
        if not user_input:
            continue

                # Invoke the agent
        try:
            response = await agent.ainvoke(
                {"messages": [HumanMessage(content=user_input)]},
                config=config
            )

            # Print the assistant's response
            if response.get("messages"):
                last_message = response["messages"][-1]
                print(f"\nAssistant: {last_message.content}\n")

        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    asyncio.run(run_agent())