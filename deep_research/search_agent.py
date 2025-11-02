from agents import Agent, WebSearchTool, ModelSettings, function_tool
import sys

from openai_azure import get_azure_client
client = get_azure_client("o1")
from tavily import TavilyClient
import os
from dotenv import load_dotenv
load_dotenv()
# Initialize clients

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Define Tavily search as a callable tool
@function_tool
def tavily_search(query: str) -> str:
    """Search the web for up-to-date information using Tavily."""
    result = tavily.search(query=query, max_results=5)
    # Convert to readable text for the model
    summaries = [r['content'] for r in result.get("results", [])]
    return "\n\n".join(summaries) if summaries else "No relevant results found."

INSTRUCTIONS = (
    "You are a research assistant. Given a search term, you search the web for that term and "
    "produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 "
    "words. Capture the main points. Write succintly, no need to have complete sentences or good "
    "grammar. This will be consumed by someone synthesizing a report, so its vital you capture the "
    "essence and ignore any fluff. Do not include any additional commentary other than the summary itself."
)

search_agent = Agent(
    name="Search agent",
    instructions=INSTRUCTIONS,
    tools=[tavily_search],
    model=client,
    model_settings=ModelSettings(tool_choice="required"),
)