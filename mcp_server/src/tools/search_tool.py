from config import config
from src.services import AzureAISearchService, AzureOpenAIService

from .vars import ELIMINATED_SEARCH_FIELDS


def search_tool(question: str, filter_model: str = ""):
    """Performs a hybrid search using Azure AI Search Service."""
    with (
        AzureOpenAIService(**config.azure_openai_config) as openai_service,
        AzureAISearchService(**config.azure_aisearch_config) as ai_search_service,
    ):
        # Vectorise the question
        vectorised_question = openai_service.get_embedding(question)

        # Do the hybrid search
        search_results = ai_search_service.hybrid_search(
            question=question,
            vectorised_question=vectorised_question,
            filter_model=filter_model,
        )

        # Post process results to eliminate certain fields
        results = []

        for result in search_results:
            result_dict = dict(result)

            for field_name in ELIMINATED_SEARCH_FIELDS:
                if field_name in result_dict:
                    del result_dict[field_name]

            results.append(result_dict)

        return results
