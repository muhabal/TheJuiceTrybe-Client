from django.urls import path

from . import views

urlpatterns = [
  path('verify-payment/', views.paymentVerification),
  path('payment-webhook/', views.paystackWebhook)
]
