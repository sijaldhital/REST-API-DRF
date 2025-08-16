from rest_framework import generics, mixins, permissions, authentication
from products.models import Product
from products.serializers import ProductSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
# from api.permissions import IsStaffEditorPermissions
# from api.authentication import TokenAuthentication
from api.mixins import StaffEditorPermissionsMixin, UserQuerySetMixin
# from django.http import Http404



# Class Based or Generics Views
class ProductListCreateAPIView(UserQuerySetMixin, StaffEditorPermissionsMixin, generics.ListCreateAPIView):
    queryset = Product.objects.all() 
    serializer_class = ProductSerializer
    # authentication_classes = [authentication.SessionAuthentication, TokenAuthentication]      #  Already defined in settings.py
    # permission_classes = [permissions.IsAdminUser, IsStaffEditorPermissions]                  # Already mentioned in permissions mixins class

    def perform_create(self, serializer):
        # serializer.save(user=self.request.user) ==> hook...passes extra data 'user' to the serializer assuming user is fk
        # print(serializer.validated_data)
        title = serializer.validated_data.get('title')
        content = serializer.validated_data.get('content')
        if not content:
            content = title

        serializer.save(user=self.request.user, content=content)    # forms.save(), models.save()
        # similar to sending a django signal 

    # def get_queryset(self, *args, **kwargs):
    #     qs = super().get_queryset(*args, **kwargs)
    #     request = self.request
    #     user = request.user 
    #     # if  not user.is_authenticated: 
    #     #     return Product.objects.none()
    #     # print(request.user)
    #     return qs.filter(user=request.user)
        
product_list_create_view = ProductListCreateAPIView.as_view()



class ProductDetailAPIView(UserQuerySetMixin, StaffEditorPermissionsMixin, generics.RetrieveAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    # permission_classes = [permissions.IsAdminUser, IsStaffEditorPermissions]
    # Product Detail View ==> lookup_field = 'pk'

product_detail_view = ProductDetailAPIView.as_view()



class ProductUpdateAPIView(UserQuerySetMixin, StaffEditorPermissionsMixin, generics.UpdateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'

    # permission_classes = [permissions.IsAdminUser, IsStaffEditorPermissions]

    def perform_update(self, serializer):                               # Pro version
        instance = serializer.save()                                    # content = serializer.validated_data.get('content')
        if not instance.content:                                        # if not content:
            instance.content = instance.title                           #    serializer.save(content=serializer.validated_data.get('title'))
            instance.save()                                             # else:
                                                                        # serializer.save()
product_update_view = ProductUpdateAPIView.as_view()



class ProductDeleteAPIView(UserQuerySetMixin, StaffEditorPermissionsMixin, generics.DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'
    # permission_classes = [permissions.IsAdminUser, IsStaffEditorPermissions]

    def perform_destroy(self, instance):
        # can alter the instance here before deletion
        super().perform_destroy(instance)

product_delete_view = ProductDeleteAPIView.as_view()



# class ProductListAPIView(generics.ListAPIView):
#     ''' Not gonna use this method '''
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

# product_list_view = ProductListAPIView.as_view()



# Mixins incase we want to customize the views using GenericAPIView or class based
class ProductMixinView(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    generics.GenericAPIView):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = 'pk'

    def get(self, request, *args, **kwargs):
        # print(args, kwargs)
        pk = kwargs.get("pk")
        if pk is not None:
            return self.retrieve(request, *args, **kwargs)  # Detail View
        return self.list(request, *args, **kwargs)    # List View
    
    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)
    
    def perform_create(self, serializer):
        content = serializer.validated_data.get('content')
        if content is None:
            content = "This is a single Generic View doing cool stuffs."

        serializer.save(content=content)

product_mixin_view = ProductMixinView.as_view()



# Function Based Views 
@api_view(['GET', 'POST'])  # Can perform PUT ==> update, DESTROY ==> delete in a single view
def product_alt_view(request, pk=None, *args, **kwargs):
    method = request.method
    if method =="GET":
        if pk is not None:
            # detail view
            obj = get_object_or_404(Product, pk=pk)
            data = ProductSerializer(obj, many=False, context={"request": request}).data
            return Response(data)

        # list view
        queryset = Product.objects.all()
        data = ProductSerializer(queryset, many=True, context={"request": request}).data     # You must pass context={"request": request} when you initialize the serializer.  Otherwise, self.context.get("request") will be None, and reverse(..., request=None) won't give you the full URL. When you pass context={"request": request} to your serializer, DRF lets your serializer access extra information outside of just the model. That request object contains: The current user, Any headers, query params, full urls 
        return Response(data)

    if method == "POST":
        # create an item
        serializer = ProductSerializer(data=request.data, context={"request": request})
        if serializer.is_valid(raise_exception=True):
             title = serializer.validated_data.get('title')
             content = serializer.validated_data.get('content')
             if content is None:
                content = title
             serializer.save(content=content)
             return Response(serializer.data)
   
        return Response({"Invalid": "Not good data"}, status=400)



# Example of pagination in a regular APIView 

# from rest_framework.views import APIView
# from rest_framework.pagination import PageNumberPagination
# from rest_framework.response import Response
# from myapp.models import Post
# from myapp.serializers import PostSerializer

# class CustomPaginatedPostView(APIView):
#     def get(self, request):
#         queryset = Post.objects.all()

#         # Step 1: Create paginator
#         paginator = PageNumberPagination()
#         paginator.page_size = 5  # Optional: override default

#         # Step 2: Paginate the queryset
#         page = paginator.paginate_queryset(queryset, request)

#         # Step 3: Serialize the page
#         serializer = PostSerializer(page, many=True)

#         # Step 4: Return paginated response
#         return paginator.get_paginated_response(serializer.data)
