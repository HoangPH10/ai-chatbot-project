import logging

from openai import AzureOpenAI

# Configure logging
logging.basicConfig(
    level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class AzureOpenAIService:
    def __init__(
        self, endpoint: str, api_key: str, api_version: str, embedding_engine: str
    ):
        self.__openai_client = AzureOpenAI(
            azure_endpoint=endpoint,
            api_key=api_key,
            api_version=api_version,
        )
        self.__embedding_engine = embedding_engine

    def generate_embedding(self, text: str):
        try:
            response = self.__openai_client.embeddings.create(
                input=text,
                engine=self.__embedding_engine,
            )
            embeddings = response.model_dump()
            logger.info("Successfully generated embedding")
            return embeddings["data"][0]["embedding"]
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return None
