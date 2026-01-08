import os

from dotenv import load_dotenv

load_dotenv(".env")


class Config:
    """Base configuration class"""

    # Azure OpenAI settings
    azure_openai_config = dict(
        endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
        api_key=os.getenv("AZURE_OPENAI_KEY"),
        api_version=os.getenv("AZURE_OPENAPI_VERSION"),
        embedding_engine=os.getenv("EMBEDDING_ENGINE"),
    )

    # Azure AI Search settings
    azure_aisearch_config = dict(
        endpoint=os.getenv("AZURE_AI_SEARCH_ENDPOINT"),
        api_key=os.getenv("AZURE_AI_SEARCH_KEY"),
        index_name=os.getenv("AZURE_AI_SEARCH_INDEX_NAME"),
        top_k=int(os.getenv("AZURE_AI_SEARCH_TOP_K", "5")),
    )


config = Config()
