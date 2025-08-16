# Usually we would do this stuff in views.py

from rest_framework import mixins,viewsets

from .models import Product
from .serializers import ProductSerializer


class ProductViewSet(viewsets.ModelViewSet):

    """
    methods -> functions or actions being called
    get -> list -> queryset
    get -> retrieve -> product instance detail view
    post -> create
    put -> update 
    patch -> partial update
    delete -> destroy 
    """

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    #permission_classes = [IsOwnerOrReadOnly]
    lookup_field = 'pk'  # default 


class ProductGenericViewSet(mixins.ListModelMixin,
                            mixins.RetrieveModelMixin,
                            viewsets.GenericViewSet):
    """
    methods -> functions being called
    get -> list -> queryset
    get -> retrieve -> product instance detail view
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'  # default 
     

# product_list_view = ProductGenericViewSet.as_view({'get': 'list'})
# product_detail_view = ProductGenericViewSet.as_view({'get': 'retrieve'})
     


