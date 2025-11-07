from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('pre-order/', views.preorder, name='pre-order'),
    path('checkout/', views.checkout, name='checkout'),
    path('verify-payment/', views.paymentVerification),
    path('payment-webhook/', views.paystackWebhook)
]
