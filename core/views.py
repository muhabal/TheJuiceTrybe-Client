from django.shortcuts import render
from django.contrib import messages

# Create your views here.

def index(request):
  print(request.user.username)
  return render(request, 'store/home.html')

def preorder(request):
  return render(request, 'store/pre-order.html')

def checkout(request):
  return render(request, 'store/checkout.html')