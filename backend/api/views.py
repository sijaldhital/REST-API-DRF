# import json
from products.serializers import ProductSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from django.forms.models import model_to_dict
# from django.http import JsonResponse
from products.models import Product



@api_view(["POST"])
def api_home(request, *args, **kwargs):
    # # json data --> request.body --> request = HttpRequest from django
    # print(request.GET) # url query params
    # body = request.body # body = byte string of json data
    # data = {}
    # try:
    #     data = json.loads(body) #string of json data ==> python dict
    # except:
    #     pass
    # print(data)
    # data['params'] = dict(request.GET)
    # data['headers'] = dict(request.headers)
    # data['content_type'] = request.content_type 
    # return JsonResponse(data)
   

   serializer = ProductSerializer(data=request.data)
   if serializer.is_valid(raise_exception=True):
      # instance = serializer.save()
      print(serializer.data)
      return Response(serializer.data)
   
   return Response({"Invalid": "Not good data"}, status=400)


   # instance = Product.objects.all().order_by("?").first()
   # returning_data = {}
   # if instance:
   #    # returning_data = model_to_dict(instance, fields=['id', 'title', 'sale_price'])
   #    returning_data = ProductSerializer(instance).data
   #    return Response(returning_data)
      # return JsonResponse(returning_data)                                                    ----|
                                                                                                #  |
   #    json_data_str = json.dumps(returning_data)                                                 |----- same 
   # return HttpResponse(json_data_str, headers={"content-type": "application/json"})          ----|
 
