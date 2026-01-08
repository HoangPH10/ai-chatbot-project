import logging

from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from azure.search.documents.models import VectorizedQuery

# Configure logging
logging.basicConfig(
    level=logging.ERROR, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class AzureAISearchService:
    _ENCODER_NAME = "cl100k-base"

    def __init__(self, endpoint: str, api_key: str, index_name: str, top_k: int = 5):
        super().__init__()
        self.__search_client = SearchClient(
            endpoint=endpoint,
            index_name=index_name,
            credential=AzureKeyCredential(api_key),
        )
        self.__top_k = top_k

    def hybrid_search(
        self,
        question: str,
        vectorised_question: list[float],
        filter_model: str,
    ):
        try:
            # Create vectorized query
            vector_query = VectorizedQuery(
                vector=vectorised_question,
                k_nearest_neighbors=self.__top_k,
                filelds="content_embedding",
            )

            filter_model = filter_model.strip()
            filter = (
                f"next2ModelName/any(g: g eq '{filter_model}')" if filter_model else ""
            )

            result = self.__search_client.search(
                search_text=question,
                vector_queries=[vector_query],
                filter=filter,
                top=self.__top_k + 10,  # Fetch extra to account for filtering
            )
            logger.info("Hybrid search executed successfully.")
            return result

        except Exception as e:
            logger.error(f"Error performing hybrid search: {e}")
            return []
