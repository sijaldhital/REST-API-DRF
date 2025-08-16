# from algoliasearch_django import algolia_engine/
from algoliasearch.search.client import SearchClientSync
from django.conf import settings
from django.http import JsonResponse

# def get_client():                                # the actual Algolia connection
#     return algolia_engine.client 

# def get_index(index_name='cfe_Product'):
#     client = get_client()                  #  This is calling algolia_engine.client
#     return client.init_index(index_name)   #  Creating an Index object


# def perform_search(query, **kwargs):
#     index = get_index()                          # get Index
#     results = index.search(query)                # do the search
#     return results 


def perform_search(query, index_name='cfe_Product', **kwargs):  # cfe_Article if we want to search for multiple indexes 
    client = SearchClientSync(
        settings.ALGOLIA['APPLICATION_ID'],
        settings.ALGOLIA['API_KEY']
    )
    response = client.search(
    search_method_params={
        "requests": [
            {
                "indexName": index_name,
                "query": query,
                "hitsPerPage": 50,
            },
        ],
    },
)
    return response
