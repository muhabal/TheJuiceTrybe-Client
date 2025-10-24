from django.urls import path
from . import views

urlpatterns = [
    path('create-account/', views.createaccount, name='create-account')
]
