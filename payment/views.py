from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
import hashlib
import hmac
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import requests
import json
from .tasks import create_order

# Create your views here.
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
  # print(f"this is response: {response.json()}")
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
    cart = json.loads(request.POST.get("cart"))
    email = request.POST["email"]
    name = request.POST["name"]
    address = request.POST["address"]
    reference = json.loads(request.POST.get("reference"))
    paystack_secret_key = settings.PAYSTACK_SECRET_KEY
    url = f"https://api.paystack.co/transaction/verify/{reference}"
    headers ={
      "Authorization": f"Bearer {paystack_secret_key}"
      }
    response = requests.get(url=url, headers=headers)
    payload = response.json()
    if response.status_code == 200 and payload["status"]:
      status = payload["data"]["status"]
      if status == 'success':
        print(cart)
        create_order(name,email,address,cart)
      return JsonResponse({"status":status})
    else:
      return HttpResponse(status = 400)
  else:
    return HttpResponse(status = 400)
