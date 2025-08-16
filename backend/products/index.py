from algoliasearch_django import AlgoliaIndex
from algoliasearch_django.decorators import register 

from .models import Product


# Algolia expects flat, JSON-serializable data. But user is a ForeignKey to a Django User model, which is a Python object, not a simple value like string or number.

@register(Product)
class ProductIndex(AlgoliaIndex):  
    should_index = 'is_public'       # Only shows public products 
    fields = [
        'title',
        'body',
        'price',
        'public',
        'user_info',
        'path',
        'endpoint',
    ]
    settings = {
        'searchableAttributes': ['title', 'body'],
        'attributesForFaceting': ['user_info', 'public'],
    }
   
    tags = 'get_tags_list'

    def get_user_info(self, obj):
        return obj.user.username if obj.user else None 
    

# @register(Product)
# class ProductIndex(AlgoliaIndex):
#     def get_record(self, instance):
#         return {
#             'title': instance.title,
#             'content': instance.content,
#             'price': instance.price,
#             'public': instance.public,
#             'user': instance.user.username,
#         }
