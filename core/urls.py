from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('pre-order/', views.preorder, name='pre-order'),
    path('checkout/', views.checkout, name='checkout'),
    path('products/', views.ProductListView.as_view()),
    path('products-confirm/', views.ProductConfirmView.as_view()),
    path('checkout-confirm/', views.CheckoutView.as_view()),
    path('receipt/<str:pk>/', views.receipt, name='receipt')
]
