from django.shortcuts import render
from django.forms import ModelForm
from django.contrib.auth import get_user_model

# Create your views here.

def createaccount(request):
  return render(request, 'account/create-account.html')
