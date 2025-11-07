from django.shortcuts import render
from django.contrib import messages
import json
from django.http import JsonResponse, HttpResponse
import requests
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
import hashlib
import hmac

# Create your views here.

def index(request):
  print(request.user.username)
  return render(request, 'store/home.html')

def preorder(request):
  return render(request, 'store/pre-order.html')

def checkout(request):
  if request.method == "POST":
    try:
      email = request.POST["email"]
      cartList = json.loads(request.POST.get("cart"))
      page = json.loads(request.POST.get("page"))
      print(cartList)
      print(page)
      
      url = "https://thejuicetrybe-production.up.railway.app/client-api/checkout-confirm/"
      payload = {"cartList":json.dumps(cartList), "page":page}
      print(payload)
      response = requests.post(url=url, data= payload)
      print(f"his is response: {response.json()}")
      data = response.json()

      # call paystack
      data = paystackInit(email, int(data["total"])*100)

    except Exception as e:
      print(e)
      data = str(e)
    return JsonResponse({'data':data})
  else:
    return render(request, 'store/checkout.html')
  
def paystackInit(email,total):
  paystack_secret_key = settings.PAYSTACK_SECRET_KEY
  url = "https://api.paystack.co/transaction/initialize"
  headers = {
   "Authorization" :  f"Bearer {paystack_secret_key}",
    "Content-Type": "application/json"
  }
  data = {
    "email": f"{email}", 
    "amount": f"{total}"
  }
  response = requests.post(url=url, headers=headers, json=data)
  print(f"this is response: {response.json()}")
  return response.json()


# paystack webhook
@csrf_exempt
def paystackWebhook(request):
  if request.method == 'POST':
    payload = request.body
    secret_key = settings.PAYSTACK_SECRET_KEY.encode("utf-8")
    signature = request.headers.get('X-Paystack-Signature')
    print(signature)
    # print(json.loads(request.body))
    computed_hash = hmac.new(secret_key, payload, hashlib.sha512).hexdigest()
    
    print(computed_hash)
    #compare hashes
    if computed_hash == signature:
      # verified request
      data = json.loads(request.body)
      print(data)
      return HttpResponse(status=200)
    else:
      return HttpResponse(status=400)
  else:
    return HttpResponse(status=400)

def paymentVerification(request):
  if request.method == "POST":
    data = json.loads(request.body)
    reference = data["reference"]
    print(reference)
    paystack_secret_key = settings.PAYSTACK_SECRET_KEY
    url = f"https://api.paystack.co/transaction/verify/{reference}"
    headers ={
      "Authorization": f"Bearer {paystack_secret_key}"
      }
    response = requests.get(url=url, headers=headers)
    payload = response.json()
    print(payload)
    if response.status_code == 200 and payload["status"]:
      status = payload["data"]["status"]
      print(status)
      return JsonResponse({"status":status})
    else:
      return HttpResponse(status = 400)
  else:
    return HttpResponse(status = 400)
