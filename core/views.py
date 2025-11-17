from django.shortcuts import render
from django.contrib import messages
import json
from django.http import JsonResponse, HttpResponse
import requests
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from payment.views import paystackInit
from .models import *
from rest_framework import generics
from .serializers import OrderSerializer
# Create your views here.

def index(request):
  print(request.user.username)
  products = Product.objects.all()
  url = "https://thejuicetrybe-production.up.railway.app/client-api/products/"
  response = requests.get(url=url)
  data = response.json()
  products, origin_keys = customProductList(data)
  context = {
    "products": products,
    "origin_keys": origin_keys
  }
  return render(request, 'store/home.html', context)

def preorder(request):
  return render(request, 'store/pre-order.html')

def checkout(request):
  if request.method == "POST":
    try:
      email = request.POST["email"]
      cartList = json.loads(request.POST.get("cart"))
      page = json.loads(request.POST.get("page"))
      # print(cartList)
      # print(page)
      
      url = "https://thejuicetrybe-production.up.railway.app/client-api/checkout-confirm/"
      payload = {"cartList":json.dumps(cartList), "page":page}
      # print(payload)
      response = requests.post(url=url, data= payload)
      # print(f"his is response: {response.json()}")
      data = response.json()

      # call paystack
      data = paystackInit(email, int(data["total"])*100)

    except Exception as e:
      print(e)
      data = str(e)
    return JsonResponse({'data':data})
  else:
    return render(request, 'store/checkout.html')
  
def customProductList(data):
  products = {}
  for item in data:
    item_name = str(item["name"])
    words = item_name.split(' ')
    name = ''
    counter = 0
    
    while counter <= len(words)-2:
      name = name + ' ' + words[counter]
      counter += 1
      name = name.lstrip()
    
    if name == 'Tigernut':
      name = 'Creamy'
    id = {"25cl":0, "50cl":1}
    try:
      if '50cl' in item_name:
        for key,value in products.items():
          if name == value["name"]:
            products[key]['price']['50cl'] = item["price"]
            products[key]['stock']['50cl'] = item["stock"]
            products[key]['month_sale']['50cl'] = item["total_sold"]
      else:
        price = {"25cl":item["price"]}
        stock = {"25cl":item["stock"]}
        month_sale = {"25cl":item["total_sold"]}
        products[data.index(item)] = {"name":name,"price":price, "stock": stock, "month_sale":month_sale, "id":id}        
    except Exception as e:
      print(str(e))
  # print(products)
  origin_keys = []
  i = 0
  while i <= (len(data)/2)-1:
    origin_keys.append(i)
    i += 1
  return products, origin_keys

def receipt(request, pk):
  order = Order.objects.get(order_id=pk)
  orderitems = order.items.all()
  context = {
    'order':order,
    'items':orderitems
  }
  return render(request, 'receipt/receipt.html', context)

class OrderListAPIView(generics.ListAPIView):
  queryset = Order.objects.prefetch_related('items__product')
  serializer_class = OrderSerializer