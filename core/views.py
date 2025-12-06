from django.shortcuts import render
from django.contrib import messages
import json
from django.http import JsonResponse, HttpResponse
import requests
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from payment.views import paystackInit
from .models import *
from rest_framework import generics, response
from .serializers import OrderSerializer, ProductsSerializer
from .utils import *
from rest_framework.views import APIView

# Create your views here.

def index(request):
  print(request.user.username)
  products = Product.objects.all()
  url = "http://127.0.0.1:8000/products/"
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


# views for handling order confirmation requests
class ProductListView(generics.ListAPIView):
  queryset = Product.objects.prefetch_related('items')
  serializer_class = ProductsSerializer

class ProductConfirmView(APIView):
  def post(self, request):
    page = request.data.get("page")
    if str(page) == 'index':
      cart = request.data.get("cartList")
    else:
      cart = request.data.get("preOrderList")
    print(page)
    print(type(cart))
    if not cart:
      return response.Response({"error":"invalid request"}, status=400)
    else:
      try:
        order_total = confirmProducts(cart, page)
        return response.Response({"total":order_total})
      except Exception as e:
        return response.Response({"error":str(e)})

class CheckoutView(APIView):
  def post(self, request):
    page = request.data.get("page")
    if str(page) == 'index':
      cart = json.loads(request.data.get("cartList"))
    else:
      cart = json.loads(request.data.get("preOrderList"))
    print(type(cart))
    if not cart:
      return response.Response({"error":"invalid request"}, status=400)
    else:
      try:
        order_total = confirmProducts(cart, page)
        return response.Response({"total":order_total})
      except Exception as e:
        return response.Response({"error":str(e)})

    

