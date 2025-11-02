# azure_client.py

import os
from openai import AsyncAzureOpenAI
from agents import OpenAIChatCompletionsModel
from dotenv import load_dotenv
load_dotenv()
def get_azure_client(model_name: str = "o1"):
    """Returns a configured Azure OpenAI client and model."""
    azure = AsyncAzureOpenAI(
        api_key=os.getenv("AZURE_OPENAI_API_KEY"),
        azure_endpoint="https://nsf-openai-dev.openai.azure.com/",
        api_version="2024-12-01-preview",
        azure_deployment=model_name
    )

    client = OpenAIChatCompletionsModel(
        model=model_name,
        openai_client=azure
    )

    return client
