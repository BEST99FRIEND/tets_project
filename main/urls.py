from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name = 'Home'),
    path('shop/', views.shop, name = 'Shop'),
    path('product-details/', views.product_details, name = 'ProductDetails'),
    path('contact/', views.contact, name = 'Contact'),
]
