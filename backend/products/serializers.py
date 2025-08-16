from rest_framework import serializers
from .models import Product
from rest_framework.reverse import reverse
from . import validators
from api.serializers import UserPublicSerializer



# class ProductInlineSerializer(serializers.Serializer):
#      url = serializers.HyperlinkedIdentityField(view_name='product-detail', lookup_field="pk", read_only=True)
#      title = serializers.CharField(read_only=True)



class ProductSerializer(serializers.ModelSerializer):
    owner = UserPublicSerializer(source='user', read_only=True)
    # related_products = ProductInlineSerializer(source='user.product_set.all', many=True, read_only=True)
    # my_user_data = serializers.SerializerMethodField(read_only=True)
    my_discount = serializers.SerializerMethodField(read_only=True)
    # edit_url = serializers.SerializerMethodField(read_only=True)
    # url = serializers.HyperlinkedIdentityField(view_name='product-detail', lookup_field="pk")
    # email = serializers.EmailField(write_only=True)
    title = serializers.CharField(validators=[validators.validate_title_no_hello, validators.unique_product_title])
    # email = serializers.EmailField(source='user.email', read_only=True)
    body = serializers.CharField(source='content')
    class Meta:
        model = Product
        fields = [
            #   'my_user_data',
              'owner',
            #   'url',
            #   'edit_url',
            #   'email',
              'pk',
              'title',
            #   'name',
              'body',
              'price',
              'sale_price',
              'my_discount',
            #   'related_products',
            'public',
            'path',
            'endpoint',
        ]

    # def validate_title(self, value):   # custom validation
    #     request = self.context.get('request')
    #     user = request.user
    #     qs = Product.objects.filter(user=user, title__iexact=value)
    #     if qs.exists():
    #         raise serializers.ValidationError(f"{value} is already a title.")
    #     return value

    # def create(self, validated_data):
    #     email = validated_data.pop('email')
    #     # return Product.objects.create(**validated_data)
    #     obj = super().create(validated_data)
    #     print(email, obj)
    #     return obj

    # def create(self, validated_data):        Usually we would do that view logic here in separate serializer and dont touch perform_create 
    # user = self.context['request'].user
    # if not validated_data.get('content'):
    #     validated_data['content'] = validated_data.get('title')
    # return Product.objects.create(user=user, **validated_data)

    
    # def update(self, instance, validated_data):
    #     email = validated_data.pop('email')
    #     return super().update(instance, validated_data)               # for attr, value in validated_data.items():
    #     # instance.title = validated_data.get('title')                    # setattr(instance, attr, value)
    #     # return instance                                             # instance.save()


    def get_edit_url(self, obj):
        request = self.context.get('request')       # Pull the request to build a full URL
        if request is None:
            return None
        return reverse("product-edit", kwargs={"pk":obj.pk}, request=request) 
        # return f"/api//products/{obj.pk}/"

                  
    def get_my_discount(self, obj):
        if not isinstance(obj, Product):
            return None 
        return obj.get_discount()
    
    # def get_my_user_data(self, obj):
    #     return {
    #         'username': obj.user.username,
    #         'id': obj.user.id
    #     }
       
        
