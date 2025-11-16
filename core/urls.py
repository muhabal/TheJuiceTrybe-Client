from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('pre-order/', views.preorder, name='pre-order'),
    path('checkout/', views.checkout, name='checkout'),
    path('receipt/<str:pk>/', views.receipt, name='receipt')
]
