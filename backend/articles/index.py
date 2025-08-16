from algoliasearch_django import AlgoliaIndex
from algoliasearch_django.decorators import register



from .models import Article


@register(Article)
class ArticleIndex(AlgoliaIndex):
    should_index = 'is_public'
    fields = ['title', 'body', 'tags', 'publish_date', 'path', 'endpoint', 'user']
    
    settings = {
        'searchableAttributes': ['title', 'body'],
        'attributesForFaceting': ['user'],
        'ranking': ['asc(publish_date)']
    }
    tags = 'get_tags_list'

    def get_raw_record(self, instance):
        return instance.to_algolia_dict()